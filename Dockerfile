FROM ubuntu:22.04

# Install LibreOffice, Python UNO, fonts, GUI libs
RUN apt-get update && apt-get install -y \
    libreoffice libreoffice-script-provider-python \
    python3 python3-pip \
    fonts-dejavu fonts-liberation \
    libxrender1 libxext6 libsm6 libgtk-3-0 libglu1-mesa \
    && apt-get clean

WORKDIR /app

COPY templates /app/templates
COPY scripts /app/scripts
VOLUME ["/app/output"]

CMD ["/bin/bash"]