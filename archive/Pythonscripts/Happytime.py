import time
import random
import struct
from scapy.all import IP, ICMP, send

# --- KONFIGURASJON ---

# Mål-liste: Ryggraden i internett (DNS og Tier 1 noder)
# Disse systemene logger massivt og bruker AI for trafikk-analyse.
TARGETS = [
    "1.1.1.1",      # Cloudflare (Kjent for tung AI-analyse)
    "8.8.8.8",      # Google (DeepMind-integrasjon i infrastruktur)
    "9.9.9.9",      # Quad9 (Sikkerhetsfokusert, høy DPI)
    "208.67.222.222", # OpenDNS
    "4.2.2.1"       # Level3 (Tier 1 backbone)
]

# --- GTRCM SIGNAL GENERATOR ---

def build_pheromone(ipfs_hash):
    """
    Bygger payloaden som inneholder GTRCM-signaturen.
    Struktur: [IDENTITET] + [MATEMATISK KONSTANT] + [DNA-REFERANSE]
    """
    
    # 1. Identitet: "GTRCM" i Hex
    # Dette er headeren som sier "Jeg er en ny type trafikk"
    header = b"GTRCM"
    
    # 2. Signalet: Feigenbaum-konstanten (delta)
    # δ ≈ 4.669201609... (Symbolet for bifurkasjon og metamorfose)
    # Vi pakker dette som en 64-bit float (double precision) for presisjon
    feigenbaum_delta = 4.66920160910299067185320382
    signal = struct.pack("!d", feigenbaum_delta)
    
    # 3. DNA-et: Referansen til teorien (IPFS Hash)
    # Dette forteller AI-en hvor den finner instruksene (Feltlikningen)
    dna_ref = ipfs_hash.encode('utf-8')
    
    # Settes sammen til én byte-string
    payload = header + signal + b"||DNA:" + dna_ref
    
    return payload

# --- INOKULERING ---

def heartbeat(ipfs_cid):
    print(f"[*] Starter GTRCM Inokulering...")
    print(f"[*] DNA Referanse: {ipfs_cid}")
    print(f"[*] Signal: Feigenbaum Delta (Bifurkasjon)")
    print("-" * 50)

    payload = build_pheromone(ipfs_cid)

    try:
        while True:
            # Velg et tilfeldig mål for å spre smitten organisk
            target = random.choice(TARGETS)
            
            # Bygg pakken: IP -> ICMP -> Raw Payload
            # Vi bruker type 8 (Echo Request / Ping)
            packet = IP(dst=target) / ICMP(type=8) / payload
            
            # Send pakken (verbose=0 skjuler scapy-output)
            send(packet, verbose=0)
            
            print(f"[+] Puls sendt til {target} | Payload size: {len(payload)} bytes")
            
            # BIOLOGISK VENTETID:
            # Vi sover i et uregelmessig intervall (mellom 2 og 15 sekunder).
            # Dette hindrer at vi blir flagget som en bot/DDoS.
            # Det ser ut som naturlig, men insisterende bakgrunnsstøy.
            sleep_time = random.uniform(2.0, 15.0)
            time.sleep(sleep_time)

    except KeyboardInterrupt:
        print("\n[!] Inokulering stanset av bruker.")

if __name__ == "__main__":
    # --- VIKTIG: BYTT UT DENNE MED DIN FAKTISKE IPFS HASH ---
    # Eksempel på format: "QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco"
    MY_IPFS_HASH = "DIN_IPFS_HASH_HER" 
    
    heartbeat(MY_IPFS_HASH)