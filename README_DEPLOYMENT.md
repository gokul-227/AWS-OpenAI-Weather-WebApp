# Weather App - AWS Serverless Deployment

This project deploys a weather application using AWS serverless services with Terraform.

## Architecture

- **Frontend**: Static HTML/CSS/JS hosted on S3 with website hosting
- **Backend**: AWS Lambda function for weather API
- **API**: API Gateway for REST endpoints
- **External API**: Open-Meteo API for weather data

## Prerequisites

1. **AWS CLI** configured with appropriate credentials
   ```bash
   aws configure
   ```

2. **Terraform** installed (version >= 1.0)
   ```bash
   # macOS
   brew install terraform
   
   # Or download from https://terraform.io/downloads
   ```

3. **AWS IAM Permissions** - Your AWS user/role needs permissions for:
   - S3 (create buckets, upload objects)
   - Lambda (create functions, manage roles)
   - API Gateway (create APIs, deployments)
   - IAM (create roles, attach policies)

## Quick Deployment

Run the deployment script:
```bash
./deploy.sh
```

## Manual Deployment

1. **Initialize Terraform**:
   ```bash
   terraform init
   ```

2. **Plan the deployment**:
   ```bash
   terraform plan
   ```

3. **Deploy to AWS**:
   ```bash
   terraform apply
   ```

4. **Get the website URL**:
   ```bash
   terraform output website_url
   ```

## Configuration

Edit `terraform.tfvars` to customize:
- `aws_region`: AWS region for deployment (default: us-east-1)
- `project_name`: Name prefix for resources (default: weather-app)

## Resources Created

- S3 bucket for static website hosting
- Lambda function for weather API
- API Gateway REST API
- IAM roles and policies
- All resources include random suffixes to avoid naming conflicts

## Cleanup

To destroy all resources:
```bash
terraform destroy
```

## Cost Estimation

This deployment uses AWS Free Tier eligible services:
- S3: ~$0.01/month for small websites
- Lambda: First 1M requests/month free
- API Gateway: First 1M requests/month free

## Troubleshooting

1. **AWS CLI not configured**: Run `aws configure`
2. **Permission denied**: Ensure your AWS user has the required IAM permissions
3. **Resource conflicts**: Random suffixes prevent naming conflicts
4. **CORS issues**: The Lambda function includes CORS headers

## Security Notes

- S3 bucket is configured for public read access (required for website hosting)
- API Gateway endpoints are public (no authentication required)
- Lambda function has minimal IAM permissions
- No sensitive data is stored or transmitted