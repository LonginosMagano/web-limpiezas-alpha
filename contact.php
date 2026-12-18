<?php
/**
 * Formulario de contacto propio: recibe el envío (form-data o JSON), lo valida
 * y lo manda por correo con mail() de PHP al buzón de la web. Sustituye al
 * formulario compartido de Formspree. No guarda nada en disco ni en base de datos.
 */
declare(strict_types=1);

$TO        = 'info@limpiezadeincendiosalpha.es';
$FROM      = 'info@limpiezadeincendiosalpha.es';
$SITE_NAME = 'Limpiezas de Incendios Alpha';
$NEXT      = '';   // URL a la que se redirige tras un envío sin JavaScript ('' = página breve de confirmación)

header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$wantsJson = (stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false)
          || (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== false);

function respond(bool $ok, int $code, string $msg): void {
    global $wantsJson, $NEXT, $SITE_NAME;
    http_response_code($code);
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $msg], JSON_UNESCAPED_UNICODE);
        exit;
    }
    if ($ok && $NEXT !== '') {
        header('Location: ' . $NEXT, true, 303);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $t = $ok ? 'Solicitud recibida' : 'No se ha podido enviar';
    echo '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' . htmlspecialchars($t) . ' · ' . htmlspecialchars($SITE_NAME) . '</title>'
       . '<style>body{font-family:system-ui,sans-serif;max-width:32rem;margin:4rem auto;padding:0 1.25rem;line-height:1.5;color:#222}a{color:#b5451b}</style></head><body>'
       . '<h1>' . htmlspecialchars($t) . '</h1><p>' . htmlspecialchars($msg) . '</p><p><a href="/">Volver a la web</a></p></body></html>';
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    respond(false, 405, 'Método no permitido.');
}

// Cuerpo: JSON o formulario clásico.
$data = $_POST;
if (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== false) {
    $raw = file_get_contents('php://input');
    $json = json_decode($raw ?: '', true);
    $data = is_array($json) ? $json : [];
}

// Honeypot: si un bot rellena el campo oculto, fingimos éxito y no enviamos nada.
if (!empty($data['_gotcha'])) {
    respond(true, 200, 'Recibido.');
}

// Solo aceptamos envíos desde la propia web.
$host = strtolower($_SERVER['HTTP_HOST'] ?? '');
foreach (['HTTP_ORIGIN', 'HTTP_REFERER'] as $h) {
    if (!empty($_SERVER[$h])) {
        $oh = strtolower((string) parse_url($_SERVER[$h], PHP_URL_HOST));
        if ($oh !== '' && $oh !== $host && $oh !== 'www.' . $host && 'www.' . $oh !== $host) {
            respond(false, 403, 'Origen no permitido.');
        }
        break;
    }
}

$clean = static function ($v): string {
    $v = is_scalar($v) ? (string) $v : '';
    $v = str_replace(["\r", "\n"], ' ', $v);
    return trim(mb_substr($v, 0, 2000));
};

$subject = $clean($data['_subject'] ?? '') ?: ('Nueva solicitud web — ' . $SITE_NAME);
$fields  = [];
$name = $phone = '';
foreach ($data as $k => $v) {
    $k = (string) $k;
    if ($k === '' || $k[0] === '_') continue;          // campos de control
    $val = $clean($v);
    if ($val === '') continue;
    $fields[$k] = $val;
    $kl = mb_strtolower($k);
    if ($name === ''  && in_array($kl, ['name', 'nombre'], true)) $name = $val;
    if ($phone === '' && in_array($kl, ['phone', 'telefono', 'teléfono', 'tel'], true)) $phone = $val;
}

if ($name === '' || $phone === '') {
    respond(false, 400, 'Faltan el nombre o el teléfono.');
}
if (!preg_match('/\d{6,}/', preg_replace('/[\s().-]/', '', $phone))) {
    respond(false, 400, 'El teléfono no parece válido.');
}
if (count($fields) > 30) {
    respond(false, 400, 'Demasiados campos.');
}

$lines = [];
foreach ($fields as $k => $v) {
    $lines[] = $k . ': ' . $v;
}
$lines[] = '';
$lines[] = 'Fecha: ' . date('d/m/Y H:i');
$lines[] = 'IP: ' . ($_SERVER['REMOTE_ADDR'] ?? '');
$lines[] = 'Navegador: ' . $clean($_SERVER['HTTP_USER_AGENT'] ?? '');
$body = implode("\n", $lines) . "\n";

$replyTo = '';
foreach (['email', 'correo', 'e-mail'] as $ek) {
    foreach ($fields as $k => $v) {
        if (mb_strtolower($k) === $ek && filter_var($v, FILTER_VALIDATE_EMAIL)) { $replyTo = $v; break 2; }
    }
}

$headers = [
    'From: ' . mb_encode_mimeheader($SITE_NAME, 'UTF-8') . ' <' . $FROM . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: PHP/' . PHP_VERSION,
];
if ($replyTo !== '') $headers[] = 'Reply-To: ' . $replyTo;

$sent = @mail($TO, mb_encode_mimeheader($subject, 'UTF-8'), $body, implode("\r\n", $headers), '-f' . $FROM);
if (!$sent) {
    respond(false, 500, 'No se ha podido enviar el correo. Llámanos por teléfono.');
}
respond(true, 200, 'Recibido. Te llamamos en breve.');
