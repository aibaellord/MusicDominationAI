# Terraform configuration for Ultimate System
# Multi-cloud support (AWS, GCP, Azure)

terraform {
  required_version = ">= 1.0"
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

# AWS Provider
provider "aws" {
  region = var.aws_region
}

# GCP Provider
provider "google" {
  project = var.gcp_project
  region  = var.gcp_region
}

# Azure Provider
provider "azurerm" {
  features {}
}

# Example: AWS EC2 Instance
resource "aws_instance" "ultimate_system" {
  ami           = var.aws_ami
  instance_type = var.instance_type
  
  tags = {
    Name = "ultimate-system"
  }
}

# Example: GCP Compute Instance
resource "google_compute_instance" "ultimate_system" {
  name         = "ultimate-system"
  machine_type = var.gcp_machine_type
  zone         = var.gcp_zone
  
  boot_disk {
    initialize_params {
      image = var.gcp_image
    }
  }
}

# Example: Azure Virtual Machine
resource "azurerm_linux_virtual_machine" "ultimate_system" {
  name                = "ultimate-system"
  resource_group_name = var.azure_resource_group
  location            = var.azure_location
  size                = var.azure_vm_size
  
  os_disk {
    caching              = "ReadWrite"
    storage_account_type = "Premium_LRS"
  }
}

