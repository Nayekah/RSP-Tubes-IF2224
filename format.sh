#!/bin/bash

echo "[*] Formatting source code with yapf..."
yapf -i -r src/

if [ $? -eq 0 ]; then
    echo "[+] Formatting complete"
else
    echo "[-] Formatting failed"
fi

echo ""