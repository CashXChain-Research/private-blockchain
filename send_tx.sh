#!/bin/bash

# Sende Transaktionen via geth console input

echo "🔄 Starte Transaktionen..."

for i in {1..5}; do
  echo "Transaktion $i..."
  
  cat <<EOF | geth attach ./validator1/data/geth.ipc 2>&1
eth.sendTransaction({from: eth.accounts[0], to: "0x1111111111111111111111111111111111111$i", value: web3.toWei(0.1, "ether")})
exit
EOF

  sleep 2
done

echo "✅ Fertig!"
