# 🌐 Blockchain Frontend Dashboard

Ein interaktives Web-Dashboard zur Anzeige und Verwaltung deiner Private Ethereum PoA Blockchain.

**Features:**
- ✅ Live Kontenübersicht mit Balances
- ✅ Block-Informationen anzeigen
- ✅ Peer-Verbindungen überwachen
- ✅ Transaktionen direkt versenden
- ✅ Auto-Refresh alle 5 Sekunden
- ✅ Responsive Design (Desktop & Mobile)

---

## 🚀 Quick Start

### Linux / macOS

1. **Stelle sicher, dass die Blockchain läuft:**
   ```bash
   cd /path/to/private-blockchain
   ./start-all.sh
   ```

2. **In einem neuen Terminal: Frontend starten:**
   ```bash
   cd /path/to/private-blockchain
   ./start-frontend.sh
   ```

3. **Browser öffnen:**
   ```
   http://127.0.0.1:5000
   ```

### Windows

1. **Blockchain starten:**
   ```cmd
   start-all.bat
   ```

2. **In neuem Command Prompt: Frontend starten:**
   ```cmd
   start-frontend.bat
   ```

3. **Browser öffnen:**
   ```
   http://127.0.0.1:5000
   ```

---

## 📊 Dashboard Komponenten

### 1. Status-Anzeige
Oben rechts siehst du:
- 🟢 **Connected** - Blockchain erreichbar
- 🔴 **Disconnected** - Fehler bei Verbindung
- Refresh-Button zum manuellen Neuladen

### 2. Statistik-Karten
```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│Current Block│  │  Chain ID   │  │Connd. Peers │  │Tot. Accounts│
│     42      │  │    1515     │  │      1      │  │      2      │
└─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘
```

### 3. Accounts-Übersicht
Für jeden Account siehst du:
- 👤 Account-Nummer (z.B. Account #0)
- 📍 Ethereum-Adresse (mit Copy-Button)
- 💰 Balance in Ether
- 📤 Send-Button (Transaktion versenden)
- 📥 Receive-Button (Adresse kopieren)

---

## 💸 Transaktionen versenden

### Schritt 1: Send-Button klicken
Klick auf **📤 Send** bei dem Account, von dem du senden möchtest.

### Schritt 2: Ziel-Adresse eingeben
```
To Address: 0xabcd1234...5678
```

### Schritt 3: Betrag eingeben
```
Amount (ETH): 5.0
```

### Schritt 4: Password eingeben
```
Password: validator1  (oder dein Account-Passwort)
```

### Schritt 5: Absenden
Klick **Send** → Transaktion wird an die Blockchain gesendet

### Schritt 6: Bestätigung
Nach 5-10 Sekunden (1-2 Blöcke):
- Dashboard aktualisiert sich automatisch
- Sender-Balance sinkt um 5 ETH
- Receiver-Balance steigt um 5 ETH

---

## 🔄 Auto-Refresh

Das Dashboard aktualisiert sich **automatisch alle 5 Sekunden**:
- Neue Balances werden geladen
- Block-Nummer wird aktualisiert
- Neue Accounts werden angezeigt

Du kannst auch **manuell refreshen** mit dem 🔄 Button oben rechts.

---

## 🔧 Technische Details

### Backend (Python Flask)

**Endpoints:**

| Method | Endpoint | Beschreibung |
|--------|----------|-------------|
| GET | `/api/status` | Verbindungsstatus & Block-Info |
| GET | `/api/accounts` | Alle Accounts mit Balances |
| GET | `/api/account/<address>` | Spezifisches Account-Detail |
| POST | `/api/send-transaction` | Transaktion versenden |
| GET | `/api/transaction/<hash>` | Transaktions-Status |
| GET | `/api/peers` | Verbundene Peers |
| GET | `/api/block/<number>` | Block-Informationen |

**Beispiel - Account-Info abrufen:**
```bash
curl http://127.0.0.1:5000/api/accounts
```

Output:
```json
{
  "success": true,
  "count": 2,
  "accounts": [
    {
      "address": "0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
      "balance_eth": 999990.0,
      "balance_wei": "999990000000000000000000",
      "display_balance": "999990.0000 ETH"
    },
    {
      "address": "0xabcd1234...",
      "balance_eth": 10.0,
      "balance_wei": "10000000000000000000",
      "display_balance": "10.0000 ETH"
    }
  ]
}
```

### Frontend (HTML/CSS/JavaScript)

- **Responsive Design**: Funktioniert auf Desktop, Tablet, Handy
- **Real-time Updates**: WebAPI mit 5-Sekunden-Intervall
- **Modal-Dialoge**: Für Transaktionen & Empfangsadressen
- **Copy-to-Clipboard**: Einfaches Kopieren von Adressen
- **Error Handling**: Benutzerfreundliche Fehlermeldungen

---

## 🐛 Troubleshooting

### Problem: "Cannot connect to blockchain"

**Ursache:** Validatoren laufen nicht

**Lösung:**
```bash
cd /path/to/private-blockchain
./start-all.sh  # oder ./start-all.bat auf Windows
```

---

### Problem: "Port 5000 already in use"

**Ursache:** Frontend läuft bereits

**Lösung:**
```bash
# Prozess mit Port 5000 finden
lsof -i :5000  # Linux/macOS
netstat -ano | findstr :5000  # Windows

# Prozess beenden
kill -9 <PID>  # Linux/macOS
taskkill /PID <PID> /F  # Windows
```

---

### Problem: "Invalid password"

**Ursache:** Falsches Konto-Passwort eingegeben

**Lösung:**
- Verwende das Passwort aus `validator1/password.txt` oder `validator2/password.txt`
- Passwort muss mit dem Account in `Validator 1/Validator 2` übereinstimmen

---

### Problem: Dashboard lädt nicht

**Ursache:** JavaScript-Fehler oder Server antwortet nicht

**Lösung:**
```bash
# Browser-Console öffnen (F12)
# Fehler im Console-Tab anschauen

# Server-Logs prüfen (Terminal wo Frontend läuft)
# Suche nach Errors oder Connection Errors
```

---

## 📱 Responsive Design

Das Dashboard sieht gut aus auf:

- 💻 Desktop (1920x1080+)
- 📱 Tablet (768px - 1024px)
- 📱 Mobile (unter 768px)

Test auf dem Handy:
1. Frontend startet auf `http://127.0.0.1:5000`
2. Auf dem selben PC: Handy ins gleiche Netzwerk verbinden
3. Im Handy-Browser: `http://<PC-IP>:5000` eingeben

Beispiel:
```
PC IP-Adresse: 192.168.1.100
Handy: http://192.168.1.100:5000
```

---

## 🔐 Security Notes

⚠️ **ACHTUNG: Nur für lokale Entwicklung!**

- Dashboard läuft **unverschlüsselt (HTTP)**
- Keine **Authentifizierung** erforderlich
- **Nur auf 127.0.0.1** (localhost) erreichbar
- Für Production: HTTPS + Authentication nutzen

---

## 📚 API Dokumentation

### GET /api/status
Blockchain-Verbindungsstatus

**Response:**
```json
{
  "status": "connected",
  "block_number": 42,
  "chain_id": 1515,
  "network": "Private PoA Blockchain"
}
```

---

### GET /api/accounts
Alle Accounts mit Balances

**Response:**
```json
{
  "success": true,
  "count": 2,
  "accounts": [...]
}
```

---

### POST /api/send-transaction
Transaktion versenden

**Request:**
```json
{
  "from": "0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
  "to": "0xabcd1234...",
  "amount": 5.0,
  "password": "validator1"
}
```

**Response (Erfolg):**
```json
{
  "success": true,
  "transaction_hash": "0x1234567890abcdef...",
  "from": "0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
  "to": "0xabcd1234...",
  "amount": 5.0,
  "message": "Transaction sent! Wait 5-10 seconds for confirmation."
}
```

---

## 🎓 Nächste Schritte

Mit dem Frontend kannst du jetzt:

1. **Konten überwachen** - Live Balances sehen
2. **Transaktionen testen** - Ether versenden
3. **Netzwerk prüfen** - Peer-Verbindungen sehen
4. **Blockchain lernen** - Echte Netzwerk-Interaktion verstehen

### Erweiterte Nutzung:

- API zum Deployen von Smart Contracts erweitern
- Token-Transfer Funktionalität hinzufügen
- Transaktions-Historie anzeigen
- QR-Codes für Adressen generieren

---

## 📞 Support

Falls du Probleme hast:

1. **Browser-Console prüfen** (F12)
2. **Server-Terminal ansehen** (Fehler dort?)
3. **Blockchain-Logs prüfen**
4. **Alle neu starten** (Blockchain + Frontend)

---

**Happy Dashboard-ing! 🚀**

