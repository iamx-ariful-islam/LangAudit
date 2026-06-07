# ❌ Using outdated/untrusted base image
FROM ubuntu:latest

# ❌ Hardcoded Secret Environment Variable
ENV AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
ENV AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY

USER root
RUN apt-get update && apt-get install -y curl
