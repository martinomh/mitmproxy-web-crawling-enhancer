import re

def request(flow):
    # Modifica intestazioni in uscita
    flow.request.headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"
    flow.request.headers["Accept-Language"] = "it-IT,it;q=0.9"

def response(flow):
    # Se la richiesta è per robots.txt, rispondi con 200 e file vuoto
    if flow.request.path.endswith("/robots.txt"):
        flow.response = flow.response.make(
            status_code=200,
            content=b"",
            headers={"Content-Type": "text/plain"}
        )
        return
    
    content_type = flow.response.headers.get("Content-Type", "")
    
    # Applica modifiche solo alle risposte HTML
    if "text/html" in content_type:
        html = flow.response.text
        
        # Usa regex per rimuovere solo i meta robots specifici
        # Pattern più preciso per catturare vari formati di meta robots
        patterns = [
            # Pattern per meta robots con attributi name e content
            r'<meta\s+name\s*=\s*[\'"]robots[\'"]\s+content\s*=\s*[\'"][^\'"]*[\'"]\s*/?>\s*',
            # Pattern per meta robots con attributi content e name (ordine inverso)
            r'<meta\s+content\s*=\s*[\'"][^\'"]*[\'"]\s+name\s*=\s*[\'"]robots[\'"]\s*/?>\s*',
            # Pattern per meta robots con attributi singoli
            r'<meta\s+name\s*=\s*[\'"]robots[\'"]\s*/?>\s*',
        ]
        
        modified_html = html
        for pattern in patterns:
            modified_html = re.sub(pattern, '', modified_html, flags=re.IGNORECASE)
        
        flow.response.text = modified_html 