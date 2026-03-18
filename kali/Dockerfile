# SickOs 滲透測試框架 - 內建 Kali Linux 環境
# 基於官方 kalilinux/kali-rolling，預裝常用滲透工具

FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive

# 安裝常用滲透測試工具（精選集，避免映像過大）
RUN apt-get update -qq && \
    apt-get install -y -qq --no-install-recommends \
    nmap \
    nikto \
    sqlmap \
    gobuster \
    dirb \
    hydra \
    whatweb \
    curl \
    wget \
    netcat-openbsd \
    masscan \
    amass \
    subfinder \
    hashcat \
    john \
    binwalk \
    exiftool \
    steghide \
    searchsploit \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# 預設保持運行，由外部 docker exec 執行命令
CMD ["sleep", "infinity"]
