# Webots R2025a on Ubuntu 22.04. The image runs the course tools as a standard user.
FROM cyberbotics/webots:R2025a-ubuntu22.04@sha256:f0023e30daf38b172e4e6ad24ed345909bcd9551df34d63d824e121a7cebf099

ADD --checksum=sha256:482ab7e324d42b0701f9ae88a8a86e9591b84a9a89d69e91d760796474609aad \
  https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.12.16%2B20261215-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz \
  /tmp/python.tar.gz
RUN mkdir -p /opt/csc440-python \
    && tar -xzf /tmp/python.tar.gz --strip-components=1 -C /opt/csc440-python \
    && rm /tmp/python.tar.gz \
    && useradd --create-home --uid 10001 --shell /bin/bash student

ENV PATH="/opt/csc440-python/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    HOME=/home/student
USER student
WORKDIR /home/student
