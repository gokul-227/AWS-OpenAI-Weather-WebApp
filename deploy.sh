#!/bin/bash

# Weather App Deployment Script
echo "🌤️ Deploying Weather App to AWS..."

# Check if AWS CLI is configured
if ! aws sts get-caller-identity &> /dev/null; then
    echo "❌ AWS CLI is not configured. Please run 'aws configure' first."
    exit 1
fi

# Check if Terraform is installed
if ! command -v terraform &> /dev/null; then
    echo "❌ Terraform is not installed. Please install Terraform first."
    exit 1
fi

# Initialize Terraform
echo "🔧 Initializing Terraform..."
terraform init

# Plan the deployment
echo "📋 Planning deployment..."
terraform plan

# Ask for confirmation
read -p "Do you want to proceed with the deployment? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Apply the configuration
    echo "🚀 Deploying to AWS..."
    terraform apply -auto-approve
    
    echo ""
    echo "✅ Deployment completed!"
    echo ""
    echo "📊 Deployment Summary:"
    terraform output
    echo ""
    echo "🌐 Your weather app is now live!"
else
    echo "❌ Deployment cancelled."
fi