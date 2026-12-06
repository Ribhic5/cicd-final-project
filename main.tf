terraform {
  required_version = ">= 1.6.0, < 2.0.0"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}
provider "docker" {}

resource "docker_network" "pipeline" {
  name = "cicd-demo-network"
}
resource "docker_volume" "mongo" {
  name = "cicd-demo-data"
}
resource "docker_image" "mongo" {
  name = "mongo:7"
}
resource "docker_container" "mongo" {
  name  = "cicd-demo-mongo"
  image = docker_image.mongo.image_id
  networks_advanced {
    name    = docker_network.pipeline.name
    aliases = ["mongo"]
  }
  volumes {
    volume_name    = docker_volume.mongo.name
    container_path = "/data/db"
  }
}
resource "docker_container" "app" {
  name  = "cicd-demo-app"
  image = var.app_image_id
  env   = ["MONGO_URI=mongodb://mongo:27017"]
  networks_advanced {
    name = docker_network.pipeline.name
  }
  ports {
    internal = 8080
    external = var.host_port
    ip       = "127.0.0.1"
  }
  depends_on = [docker_container.mongo]
}
