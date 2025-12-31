# 🔌 Guide Complet : Connecter Arduino au Projet Django

## 📋 Vue d'ensemble

Ce guide vous explique comment connecter votre Arduino ESP8266 avec capteur DHT11 à votre projet Django pour envoyer automatiquement les données de température et d'humidité.

---

## 🛠️ Matériel Nécessaire

1. **Arduino ESP8266** (NodeMCU, Wemos D1 Mini, etc.)
2. **Capteur DHT11** (ou DHT22)
3. **Câbles de connexion** (jumpers)
4. **Câble USB** pour programmer l'Arduino
5. **Ordinateur** avec Arduino IDE installé
6. **Connexion WiFi** (pour l'ESP8266)

---

## 📦 Étape 1 : Installation des Bibliothèques Arduino

### 1.1 Ouvrir Arduino IDE

1. Téléchargez et installez **Arduino IDE** depuis [arduino.cc](https://www.arduino.cc/en/software)
2. Ouvrez Arduino IDE

### 1.2 Installer les bibliothèques nécessaires

Allez dans **Outils → Gérer les bibliothèques** et installez :

1. **ESP8266WiFi** (généralement inclus avec le support ESP8266)
2. **ESP8266HTTPClient** (généralement inclus)
3. **DHT sensor library** par Adafruit
   - Recherchez "DHT sensor library"
   - Installez la version par **Adafruit**
4. **ArduinoJson** par Benoit Blanchon
   - Recherchez "ArduinoJson"
   - Installez la version **6.x** (ou 7.x)

### 1.3 Configurer le support ESP8266

1. Allez dans **Fichier → Préférences**
2. Dans **URL de gestionnaire de cartes supplémentaires**, ajoutez :
   ```
   http://arduino.esp8266.com/stable/package_esp8266com_index.json
   ```
3. Allez dans **Outils → Type de carte → Gestionnaire de cartes**
4. Recherchez "esp8266" et installez "esp8266 by ESP8266 Community"
5. Sélectionnez votre carte : **Outils → Type de carte → NodeMCU 1.0 (ESP-12E Module)** (ou votre modèle)

---

## 🔌 Étape 2 : Branchement du Capteur DHT11

### 2.1 Connexions physiques

Connectez le capteur DHT11 à l'ESP8266 :

```
DHT11          ESP8266
━━━━━━━━━━━━━━━━━━━━━━━━━━
VCC (Pin 1) →  3.3V
DATA (Pin 2) → D4 (GPIO 4)
NC (Pin 3)  →  (Non connecté)
GND (Pin 4) →  GND
```

**Note :** 
- Pour DHT22, les connexions sont identiques
- Vous pouvez utiliser une autre broche (D2, D5, etc.) mais modifiez le code en conséquence
- Ajoutez une résistance pull-up de 10kΩ entre DATA et 3.3V si nécessaire

### 2.2 Schéma de connexion

```
ESP8266 (NodeMCU)
    │
    ├── 3.3V ────┐
    │            │
    ├── D4 ──────┤─── DATA (DHT11)
    │            │
    ├── GND ─────┘─── GND (DHT11)
    │
    └── 3.3V ──────── VCC (DHT11)
```

---

## 💻 Étape 3 : Code Arduino

### 3.1 Code complet pour ESP8266

Copiez ce code dans Arduino IDE :

```cpp
#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <DHT.h>
#include <ArduinoJson.h>

// ============================================
// CONFIGURATION WIFI
// ============================================
const char* WIFI_SSID = "VOTRE_NOM_WIFI";        // ⚠️ MODIFIEZ ICI
const char* WIFI_PASSWORD = "VOTRE_MOT_DE_PASSE"; // ⚠️ MODIFIEZ ICI

// ============================================
// CONFIGURATION CAPTEUR DHT11
// ============================================
#define DHTPIN D4          // Broche de données (GPIO 4)
#define DHTTYPE DHT11      // Type de capteur (DHT11 ou DHT22)
DHT dht(DHTPIN, DHTTYPE);

// ============================================
// CONFIGURATION SERVEUR DJANGO
// ============================================
// Pour serveur LOCAL (développement)
const char* SERVER_URL = "http://192.168.1.XXX:8000/api/post/"; // ⚠️ MODIFIEZ ICI

// Pour serveur en PRODUCTION (si déployé)
// const char* SERVER_URL = "https://votre-domaine.com/api/post/";

// ============================================
// INTERVALLE D'ENVOI
// ============================================
const unsigned long INTERVAL = 60000;  // 60 secondes (1 minute)
// const unsigned long INTERVAL = 300000;  // 5 minutes
// const unsigned long INTERVAL = 1200000; // 20 minutes

unsigned long previousMillis = 0;

// ============================================
// FONCTIONS
// ============================================

void setup() {
  Serial.begin(115200);  // Vitesse de communication série
  delay(1000);
  
  Serial.println();
  Serial.println("========================================");
  Serial.println("  Projet IoT - Monitoring DHT11");
  Serial.println("  Projet Amine");
  Serial.println("========================================");
  Serial.println();
  
  // Initialiser le capteur DHT11
  dht.begin();
  Serial.println("✅ Capteur DHT11 initialisé");
  Serial.print("📌 Broche : D");
  Serial.println(DHTPIN);
  Serial.println();
  
  // Connexion WiFi
  connectWiFi();
  
  // Premier envoi immédiat
  envoyerDonnees();
}

void loop() {
  unsigned long currentMillis = millis();
  
  // Envoyer les données à intervalle régulier
  if (currentMillis - previousMillis >= INTERVAL) {
    previousMillis = currentMillis;
    envoyerDonnees();
  }
  
  delay(1000);  // Petite pause
}

// ============================================
// CONNEXION WIFI
// ============================================
void connectWiFi() {
  Serial.print("🔌 Connexion au WiFi : ");
  Serial.println(WIFI_SSID);
  
  WiFi.mode(WIFI_STA);  // Mode station (client)
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 30) {
    delay(500);
    Serial.print(".");
    attempts++;
  }
  
  Serial.println();
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("✅ WiFi connecté avec succès !");
    Serial.print("📶 Adresse IP : ");
    Serial.println(WiFi.localIP());
    Serial.print("📡 Force du signal (RSSI) : ");
    Serial.print(WiFi.RSSI());
    Serial.println(" dBm");
    Serial.println();
  } else {
    Serial.println("❌ Échec de la connexion WiFi");
    Serial.println("💡 Vérifiez le nom et le mot de passe WiFi");
    Serial.println();
  }
}

// ============================================
// ENVOI DES DONNÉES VERS DJANGO
// ============================================
void envoyerDonnees() {
  // Vérifier la connexion WiFi
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("⚠️ WiFi déconnecté, tentative de reconnexion...");
    connectWiFi();
    
    if (WiFi.status() != WL_CONNECTED) {
      Serial.println("❌ Impossible d'envoyer les données (WiFi non connecté)");
      return;
    }
  }
  
  // Lire les données du capteur
  float temperature = dht.readTemperature();
  float humidite = dht.readHumidity();
  
  // Vérifier si la lecture est valide
  if (isnan(temperature) || isnan(humidite)) {
    Serial.println("❌ Erreur de lecture du capteur DHT11");
    Serial.println("💡 Vérifiez les connexions du capteur");
    return;
  }
  
  // Afficher les données dans le moniteur série
  Serial.println("----------------------------------------");
  Serial.println("📊 NOUVELLE MESURE");
  Serial.println("----------------------------------------");
  Serial.print("🌡️  Température : ");
  Serial.print(temperature);
  Serial.println(" °C");
  Serial.print("💧 Humidité : ");
  Serial.print(humidite);
  Serial.println(" %");
  Serial.println();
  
  // Créer le JSON
  StaticJsonDocument<200> doc;
  doc["temp"] = temperature;
  doc["hum"] = humidite;
  
  String jsonString;
  serializeJson(doc, jsonString);
  
  Serial.print("📦 JSON à envoyer : ");
  Serial.println(jsonString);
  Serial.println();
  
  // Envoyer vers Django
  WiFiClient client;
  HTTPClient http;
  
  http.begin(client, SERVER_URL);
  http.addHeader("Content-Type", "application/json");
  http.setTimeout(10000);  // Timeout de 10 secondes
  
  Serial.print("🚀 Envoi vers : ");
  Serial.println(SERVER_URL);
  
  int httpResponseCode = http.POST(jsonString);
  
  // Afficher le résultat
  if (httpResponseCode > 0) {
    Serial.print("✅ Code HTTP : ");
    Serial.println(httpResponseCode);
    
    String response = http.getString();
    Serial.print("📥 Réponse serveur : ");
    Serial.println(response);
    
    if (httpResponseCode == 201) {
      Serial.println("✅ Données enregistrées avec succès dans Django !");
    } else if (httpResponseCode == 200) {
      Serial.println("✅ Données reçues par le serveur !");
    }
  } else {
    Serial.print("❌ Erreur HTTP : ");
    Serial.println(httpResponseCode);
    Serial.print("💡 Message : ");
    Serial.println(http.errorToString(httpResponseCode));
    Serial.println();
    Serial.println("🔍 Vérifications à faire :");
    Serial.println("   1. Le serveur Django est-il démarré ?");
    Serial.println("   2. L'URL est-elle correcte ?");
    Serial.println("   3. L'IP du serveur est-elle accessible ?");
    Serial.println("   4. Le port 8000 est-il ouvert ?");
  }
  
  http.end();
  Serial.println("----------------------------------------");
  Serial.println();
}

```

### 3.2 Modifications à faire dans le code

**⚠️ IMPORTANT : Modifiez ces lignes :**

1. **WiFi** (lignes 10-11) :
   ```cpp
   const char* WIFI_SSID = "VOTRE_NOM_WIFI";
   const char* WIFI_PASSWORD = "VOTRE_MOT_DE_PASSE";
   ```

2. **URL du serveur Django** (ligne 18) :
   ```cpp
   const char* SERVER_URL = "http://192.168.1.XXX:8000/api/post/";
   ```
   Remplacez `192.168.1.XXX` par l'IP de votre ordinateur (voir étape 4)

3. **Intervalle d'envoi** (ligne 23) :
   ```cpp
   const unsigned long INTERVAL = 60000;  // 60 secondes
   ```

---

## 🖥️ Étape 4 : Configuration du Serveur Django

### 4.1 Trouver l'adresse IP de votre ordinateur

#### Sur Windows :
```bash
# Ouvrez PowerShell ou CMD
ipconfig

# Cherchez "Adresse IPv4" sous votre connexion WiFi/Ethernet
# Exemple : 192.168.1.100
```

#### Sur Linux/Mac :
```bash
# Terminal
ifconfig
# ou
ip addr show

# Cherchez "inet" sous wlan0 ou eth0
# Exemple : 192.168.1.100
```

### 4.2 Démarrer le serveur Django

**⚠️ IMPORTANT :** Utilisez `0.0.0.0` pour accepter les connexions depuis le réseau local :

```bash
# Allez dans le dossier du projet
cd GI5

# Activez l'environnement virtuel
.\venv\Scripts\Activate.ps1  # PowerShell
# ou
venv\Scripts\activate.bat      # CMD

# Démarrez le serveur sur toutes les interfaces
python manage.py runserver 0.0.0.0:8000
```

**Note :** Le serveur sera accessible sur :
- `http://127.0.0.1:8000/` (depuis votre ordinateur)
- `http://192.168.1.XXX:8000/` (depuis le réseau local, y compris Arduino)

### 4.3 Vérifier que l'API fonctionne

Testez l'API depuis votre navigateur ou avec curl :

```bash
# Test avec curl (PowerShell/CMD)
curl -X POST http://127.0.0.1:8000/api/post/ -H "Content-Type: application/json" -d "{\"temp\":25.5,\"hum\":60.0}"
```

Ou testez depuis le dashboard Django :
1. Allez sur `http://127.0.0.1:8000/`
2. Utilisez le formulaire "Tester l'API (POST)"
3. Entrez des valeurs et cliquez sur "Envoyer"

---

## 📤 Étape 5 : Téléverser le Code sur Arduino

### 5.1 Vérifier les paramètres

1. **Sélectionnez la carte** : **Outils → Type de carte → NodeMCU 1.0 (ESP-12E Module)**
2. **Sélectionnez le port** : **Outils → Port → COM3** (ou votre port)
3. **Vitesse** : **Outils → Vitesse de transmission → 115200**

### 5.2 Compiler et téléverser

1. Cliquez sur **✓ Vérifier** pour compiler le code
2. Si pas d'erreur, cliquez sur **→ Téléverser**
3. Attendez que le téléversement se termine

### 5.3 Ouvrir le moniteur série

1. Allez dans **Outils → Moniteur série**
2. Réglez la vitesse sur **115200 bauds**
3. Vous devriez voir les messages de connexion WiFi et d'envoi de données

---

## ✅ Étape 6 : Vérification et Test

### 6.1 Vérifier dans le moniteur série

Vous devriez voir :
```
========================================
  Projet IoT - Monitoring DHT11
  Projet Amine
========================================

✅ Capteur DHT11 initialisé
📌 Broche : D4

🔌 Connexion au WiFi : VOTRE_WIFI
..........
✅ WiFi connecté avec succès !
📶 Adresse IP : 192.168.1.50
📡 Force du signal (RSSI) : -45 dBm

----------------------------------------
📊 NOUVELLE MESURE
----------------------------------------
🌡️  Température : 25.30 °C
💧 Humidité : 60.50 %

📦 JSON à envoyer : {"temp":25.30,"hum":60.50}

🚀 Envoi vers : http://192.168.1.100:8000/api/post/
✅ Code HTTP : 201
📥 Réponse serveur : {"id":1,"temp":25.30,"hum":60.50,"dt":"2024-01-15T10:30:00Z"}
✅ Données enregistrées avec succès dans Django !
----------------------------------------
```

### 6.2 Vérifier dans Django

1. **Dashboard** : Allez sur `http://127.0.0.1:8000/`
   - Les cartes de température et humidité doivent se mettre à jour

2. **Admin Django** : Allez sur `http://127.0.0.1:8000/admin/`
   - **DHT → Dht11s** : Vous devriez voir les nouvelles données

3. **API** : Allez sur `http://127.0.0.1:8000/api/`
   - Vous devriez voir toutes les données en JSON

---

## 🔧 Dépannage

### Problème 1 : WiFi ne se connecte pas

**Solutions :**
- Vérifiez le nom et le mot de passe WiFi
- Vérifiez que le WiFi est en 2.4 GHz (ESP8266 ne supporte pas le 5 GHz)
- Vérifiez la distance entre l'ESP8266 et le routeur

### Problème 2 : Erreur HTTP -1 ou timeout

**Solutions :**
- Vérifiez que le serveur Django tourne : `python manage.py runserver 0.0.0.0:8000`
- Vérifiez l'IP dans le code Arduino (doit correspondre à l'IP de votre PC)
- Vérifiez que le firewall Windows n'bloque pas le port 8000
- Testez l'URL depuis un navigateur : `http://192.168.1.XXX:8000/api/`

### Problème 3 : Erreur de lecture DHT11

**Solutions :**
- Vérifiez les connexions du capteur
- Vérifiez que la broche est correcte (D4 dans le code)
- Attendez 2 secondes entre les lectures
- Vérifiez l'alimentation (3.3V)

### Problème 4 : Erreur 403 Forbidden

**Solutions :**
- ✅ L'API est publique, ce problème ne devrait pas arriver
- Si cela arrive, vérifiez que `DHT/api.py` a bien `permission_classes = [AllowAny]`

### Problème 5 : Données ne s'affichent pas dans Django

**Solutions :**
- Vérifiez les logs du serveur Django (dans le terminal)
- Vérifiez la base de données dans l'admin Django
- Vérifiez que le JavaScript du dashboard fonctionne (F12 → Console)

---

## 🔒 Configuration Firewall (Windows)

Si l'Arduino ne peut pas se connecter :

1. Ouvrez **Pare-feu Windows Defender**
2. Cliquez sur **Paramètres avancés**
3. **Règles de trafic entrant → Nouvelle règle**
4. **Port → TCP → Port spécifique : 8000**
5. **Autoriser la connexion**
6. **Tous les profils**
7. Nommez la règle : "Django Development Server"

---

## 📊 Format des Données

### Données envoyées par Arduino :
```json
{
  "temp": 25.5,
  "hum": 60.0
}
```

### Réponse du serveur Django :
```json
{
  "id": 1,
  "temp": 25.5,
  "hum": 60.0,
  "dt": "2024-01-15T10:30:00Z"
}
```

---

## 🚀 Améliorations Possibles

1. **Ajouter un écran LCD** pour afficher les données localement
2. **Ajouter des LED** pour indiquer le statut (WiFi, envoi, erreur)
3. **Ajouter un bouton** pour forcer l'envoi manuel
4. **Gérer le deep sleep** pour économiser la batterie
5. **Ajouter un capteur de batterie** pour surveiller l'alimentation

---

## 📝 Résumé des Étapes

1. ✅ Installer les bibliothèques Arduino
2. ✅ Brancher le capteur DHT11
3. ✅ Modifier le code Arduino (WiFi, URL serveur)
4. ✅ Trouver l'IP de votre ordinateur
5. ✅ Démarrer Django avec `0.0.0.0:8000`
6. ✅ Téléverser le code sur Arduino
7. ✅ Vérifier dans le moniteur série
8. ✅ Vérifier dans Django

---

## 🎯 Prochaines Étapes

Une fois la connexion établie :
- Les données seront envoyées automatiquement toutes les minutes (ou selon l'intervalle configuré)
- Les incidents seront détectés automatiquement si temp < 2°C ou > 8°C
- Les alertes seront envoyées si temp > 20°C
- Vous pouvez visualiser les données en temps réel sur le dashboard

---

**Bon courage avec votre projet ! 🚀**


