resource "openfaas_function" "hello" {
  name  = "hello-world"
  image = "${var.docker_username}/hello-world:latest"

  env_vars = {
    write_debug = "true"
  }
}
