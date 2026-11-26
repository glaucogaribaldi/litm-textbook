<?php
if (isset($_GET['code'])) {
    $code = $_GET['code'];
    file_put_contents('spotify_code.txt', $code);
    echo '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Spotify Collegato</title>';
    echo '<style>body{background:#0d1117;color:#fff;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;}</style></head>';
    echo '<body><div style="background:#161b22;padding:30px;border-radius:12px;border:1px solid #30363d;text-align:center;">';
    echo '<h1 style="color:#238636;">✅ Spotify Collegato con Successo!</h1>';
    echo '<p style="color:#8b949e;">Il codice di autorizzazione è stato registrato sul server.</p>';
    echo '<p>Puoi tornare su OpenClaw: sto creando le 8 playlist ufficiali!</p>';
    echo '</div></body></html>';
} else {
    echo 'Nessun codice ricevuto.';
}
?>