import boto3
from PIL import Image
from io import BytesIO
import urllib.parse
import os

s3 = boto3.client("s3")
sns = boto3.client("sns")

# S3 output folders
RESIZED_PREFIX = "resized/"
THUMBNAIL_PREFIX = "thumbnails/"
COMPRESSED_PREFIX = "compressed/"

# SNS Topic
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]


def lambda_handler(event, context):

    print("Image processing started")

    record = event["Records"][0]

    print(f"record: {record}")

    bucket = record["s3"]["bucket"]["name"]

    key = urllib.parse.unquote_plus(
        record["s3"]["object"]["key"]
    )
    print(f"key: {key}")
    print(f"Bucket: {bucket}")
    print(f"Input file: {key}")

    # Process only files uploaded to original/
    if not key.startswith("original/"):
        print("File is not inside original/. Skipping.")

        return {
            "statusCode": 200,
            "body": "File skipped"
        }

    try:

        # ==================================
        # DOWNLOAD IMAGE FROM S3
        # ==================================

        response = s3.get_object(
            Bucket=bucket,
            Key=key
        )

        image_data = response["Body"].read()

        # Open image using Pillow
        image = Image.open(
            BytesIO(image_data)
        )

        print(f"Original image size: {image.size}")

        filename = os.path.basename(key)

        filename_without_ext = os.path.splitext(
            filename
        )[0]

        # ==================================
        # 1. RESIZED IMAGE
        # ==================================

        resized_image = image.copy()

        resized_image.thumbnail(
            (800, 800)
        )

        resized_buffer = BytesIO()

        resized_image.convert("RGB").save(
            resized_buffer,
            format="JPEG",
            quality=80
        )

        resized_buffer.seek(0)

        resized_key = (
            RESIZED_PREFIX
            + filename_without_ext
            + "_resized.jpg"
        )

        s3.put_object(
            Bucket=bucket,
            Key=resized_key,
            Body=resized_buffer.getvalue(),
            ContentType="image/jpeg"
        )

        print(
            f"Resized image saved: {resized_key}"
        )

        # ==================================
        # 2. THUMBNAIL
        # ==================================

        thumbnail = image.copy()

        thumbnail.thumbnail(
            (200, 200)
        )

        thumbnail_buffer = BytesIO()

        thumbnail.convert("RGB").save(
            thumbnail_buffer,
            format="JPEG",
            quality=75
        )

        thumbnail_buffer.seek(0)

        thumbnail_key = (
            THUMBNAIL_PREFIX
            + filename_without_ext
            + "_thumbnail.jpg"
        )

        s3.put_object(
            Bucket=bucket,
            Key=thumbnail_key,
            Body=thumbnail_buffer.getvalue(),
            ContentType="image/jpeg"
        )

        print(
            f"Thumbnail saved: {thumbnail_key}"
        )

        # ==================================
        # 3. COMPRESSED IMAGE
        # ==================================

        compressed_buffer = BytesIO()

        image.convert("RGB").save(
            compressed_buffer,
            format="JPEG",
            quality=60,
            optimize=True
        )

        compressed_buffer.seek(0)

        compressed_key = (
            COMPRESSED_PREFIX
            + filename_without_ext
            + "_compressed.jpg"
        )

        s3.put_object(
            Bucket=bucket,
            Key=compressed_key,
            Body=compressed_buffer.getvalue(),
            ContentType="image/jpeg"
        )

        print(
            f"Compressed image saved: {compressed_key}"
        )

        # ==================================
        # SNS NOTIFICATION
        # ==================================

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="Image Processing Completed",
            Message=f"""
Image processing completed successfully.

Input Image:
{key}

Resized Image:
{resized_key}

Thumbnail:
{thumbnail_key}

Compressed Image:
{compressed_key}

Bucket:
{bucket}
"""
        )

        print(
            "SNS notification sent successfully"
        )

        # ==================================
        # SUCCESS RESPONSE
        # ==================================

        print(
            "All image processing completed successfully"
        )

        return {
            "statusCode": 200,
            "body": "Resize, thumbnail, compression and SNS notification completed successfully"
        }

    except Exception as e:

        print(
            f"Image processing failed: {str(e)}"
        )

        # Send failure notification
        try:

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject="Image Processing Failed",
                Message=f"""
Image processing failed.

Input Image:
{key}

Bucket:
{bucket}

Error:
{str(e)}
"""
            )

            print(
                "Failure notification sent successfully"
            )

        except Exception as sns_error:

            print(
                f"SNS notification failed: {str(sns_error)}"
            )

        # Make Lambda report the original error
        raise
