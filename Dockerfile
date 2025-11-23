FROM ubuntu:22.04

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Update packages and install dependencies
RUN apt-get update && \
    apt-get install -y sudo git python3 python3-pip iproute2 iputils-ping net-tools iperf3 openvswitch-switch && \
    apt-get clean

# Install Mininet from source (official GitHub)
RUN git clone https://github.com/mininet/mininet.git /opt/mininet && \
    /opt/mininet/util/install.sh -nfv

# Install Python testing libraries
RUN pip install pytest scapy

# Set working directory
WORKDIR /workspace
