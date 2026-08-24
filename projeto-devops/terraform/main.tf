terraform {
  required_version = ">= 1.0"

  required_providers {
    local = {
      source = "hashicorp/local"
    }
  }
}

provider "local" {}

resource "local_file" "projeto" {
  filename = "${path.module}/infraestrutura.txt"
  content  = "Infraestrutura do projeto DevOps criada pelo Terraform."
}
