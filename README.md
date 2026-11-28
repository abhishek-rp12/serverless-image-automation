# Serverless Image Automation using AWS

An automated serverless image processing system built using **Amazon S3, AWS Lambda, Python (Pillow), Amazon SNS, and Amazon CloudWatch**.

The project automatically resizes images, generates thumbnails, compresses images, and sends email notifications whenever a new image is uploaded to an Amazon S3 bucket.

## 📌 Project Overview

In many organizations, administrators manually resize, compress, and create thumbnails for high-resolution images. This process takes time and effort.

This project automates the entire image processing workflow using AWS serverless services.

Whenever an image is uploaded to the `original/` folder in Amazon S3, an AWS Lambda function is automatically triggered to process the image and store the generated outputs in separate S3 folders.

## 🎯 Project Objectives

- Automate image resizing and compression.
- Generate image thumbnails automatically.
- Reduce manual image processing work.
- Store processed images in separate S3 folders.
- Send email notifications after processing.
- Monitor execution through CloudWatch logs.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Amazon S3 | Stores original and processed images |
| AWS Lambda | Executes image processing automatically |
| Python 3.12 | Lambda programming language |
| Pillow | Image resizing, thumbnail generation and compression |
| AWS IAM | Manages service permissions |
| Amazon SNS | Sends email notifications |
| Amazon CloudWatch | Monitors execution and stores logs |

## 🏗️ System Architecture

1. User uploads an image to the Amazon S3 `original/` folder.
2. S3 triggers the Lambda function through an object-created event.
3. Lambda downloads the original image.
4. Pillow processes the image into three different outputs.
5. Processed images are uploaded to separate S3 folders.
6. Amazon SNS sends an email notification.
7. CloudWatch records the execution logs.

## 📂 S3 Bucket Structure

```text
college-image-manager-2026-abhishek/
│
├── original/
│   └── uploaded-image.jpg
│
├── resized/
│   └── uploaded-image_resized.jpg
│
├── thumbnails/
│   └── uploaded-image_thumbnail.jpg
│
└── compressed/
    └── uploaded-image_compressed.jpg
```

## 🖼️ Image Processing Configuration

| Output | Maximum Dimensions | JPEG Quality |
|---|---:|---:|
| Resized Image | 800 × 800 | 80 |
| Thumbnail | 200 × 200 | 75 |
| Compressed Image | Original dimensions | 60 |

The compressed image also uses Pillow's JPEG optimization option.

## ⚙️ AWS Configuration

- **Lambda Function:** `college-image-processor`
- **Runtime:** Python 3.12
- **AWS Region:** US East (N. Virginia) – `us-east-1`
- **S3 Event:** `s3:ObjectCreated:*`
- **Input Prefix:** `original/`
- **Image Library:** Pillow Lambda Layer
- **SNS Topic:** `college-image-notifications`

## 📧 Email Notifications

Amazon SNS is used to send email notifications.

Two notification types are implemented:

- **Success Notification:** Sent after all image processing operations complete successfully.
- **Failure Notification:** Sent when image processing encounters an error.

## 📊 Monitoring and Logging

Amazon CloudWatch is used to monitor Lambda execution.

The function records messages such as:

- Image processing started.
- Original image size.
- Resized image saved.
- Thumbnail saved.
- Compressed image saved.
- SNS notification sent successfully.
- All image processing completed successfully.

Error messages are also recorded for troubleshooting.

## 🔐 Security and Permissions

AWS IAM is used to provide the required permissions for the Lambda execution role.

The function requires permissions for:
- Reading original images from S3.
- Uploading processed images to S3.
- Publishing messages to Amazon SNS.
- Writing execution logs to CloudWatch.

Sensitive information such as AWS credentials, account IDs, private resource identifiers and confidential configuration should not be committed to this public repository.

## 🚀 Expected Results

After uploading an image to the `original/` folder:

- A resized image is generated.
- A thumbnail is generated.
- A compressed image is generated.
- All processed images are stored in their respective S3 folders.
- An email notification is sent.
- Execution details are available in CloudWatch.

## 📚 Learning Outcomes

Through this project, I gained practical experience with:

- AWS serverless architecture.
- Amazon S3 event notifications.
- AWS Lambda automation.
- Python image processing using Pillow.
- IAM permissions and access management.
- Amazon SNS email notifications.
- CloudWatch monitoring and logging.

## 👨‍💻 Author

**Abhishek RP**

GitHub: [abhishek-rp12](https://github.com/abhishek-rp12)

---

⭐ If you find this project useful, feel free to explore the repository.

**Project:** Serverless Image Automation using AWS
