variable "app_image_id" {
  description = "ID of the application image built before Terraform apply"
  type        = string
}
variable "host_port" {
  description = "Loopback HTTP port"
  type        = number
  default     = 8080
}
