# Cliente SMTP básico — construcción manual del diálogo SMTP
# RESTRICCIÓN: Prohibido usar la librería smtplib.

from socket import *

# DATOS DE CONEXIÓN

# Completar con el servidor de correo real (p.ej. smtp.dominio.edu.ar) o 'localhost' para pruebas locales.
MAIL_SERVER = 'localhost' # Servidor SMTP utilizado para las pruebas locales.
SMTP_PORT   =  1025     #mayor a 1024

# Direcciones del remitente y destinatario
FROM_ADDR = 'alumno@ejemplo.com'
TO_ADDR   = 'destinatario@ejemplo.com'

# CONSTRUCCIÓN DEL MENSAJE

# Cabeceras SMTP que forman parte del correo
msg_header =  ('From: alumno@ejemplo.com\r\n'
               'To: destinatario@ejemplo.com\r\n '
               'Cc: hola@ejemplo.com \r\n'
               'Date: Mon, 01 Jun 2026 10:03:34 \r\n'
               'Subject: TP redes\r\n')

# Cuerpo del mensaje
msg_body   = '\r\nContenido del mail. Probando Conexión'
# Línea que indica el final del mensaje SMTP
msg_end    = '.\r\n'


# 1. CREAR SOCKET TCP Y CONECTAR AL SERVIDOR
# CONEXIÓN TCP

#Creamos socket TCP para establecer conexión
clientesocket= socket(AF_INET, SOCK_STREAM)

# Establece la conexión con el servidor SMTP 
clientesocket.connect((MAIL_SERVER, SMTP_PORT))

# Leer respuesta de bienvenida — debe comenzar con '220'
recv = clientesocket.recv(1024).decode()
print('S:', recv, end='')
if recv[:3] != '220':
    raise Exception(f'Error: Se esperaba 220, se recibió: {recv[:3]}')

# ─── 2. HELO ───────────────────────────────────────────────────────────────
# HELO permite identificar al cliente frente al servidor SMTP.
# El servidor debe responder con código 250.
# Se identifica el cliente al servidor.
helo_cmd = 'HELO cliente.ejemplo.com\r\n'
clientesocket.send(helo_cmd.encode())
print('C:', helo_cmd, end='')
recv1 = clientesocket.recv(1024).decode()
print('S:', recv1, end='')
if recv1[:3] != '250':
    raise Exception(f'Error HELO: {recv1[:3]}')

# ─── 3. COMPLETAR EL ENVIO DEL RESTO DE COMANDOS ──────────────────────────────────────────────────────────
# COMPLETAR: Construir y enviar los comandos típicos. Leer y verificar la respuesta de cada comando.
# Pista: Sigan el gráfico del enunciado y presten atención a como se envia las lineas de header y el cuerpo del mail.

mail_from= f'MAIL FROM:<{FROM_ADDR}>\r\n' 
# MAIL FROM indica la dirección de correo del remitente.
# El servidor valida el formato y responde con 250 si lo acepta.
clientesocket.send(mail_from.encode())
print('C:', mail_from, end='')
recv2 = clientesocket.recv(1024).decode()
print('S:', recv2, end='')
if recv2[:3] != '250':
    raise Exception(f'Error MAIL FROM: {recv2[:3]}')

# RCPT TO especifica el destinatario del mensaje.
# El servidor verifica que puede recibir correos para dicho destinatario.
rcpt_to_cmd= f'RCPT TO: <{TO_ADDR}>\r\n'
clientesocket.send(rcpt_to_cmd.encode())
print('C:', rcpt_to_cmd, end='')
recv3 = clientesocket.recv(1024).decode()
print('S:', recv3, end='')
if recv3[:3] != '250':
    raise Exception(f'Error RCPT TO: {recv3[:3]}')

# DATA indica que a continuación se enviará el contenido del correo.
# El servidor responde con 354 para indicar que está listo para recibirlo.
data_cmd= 'DATA\r\n'
clientesocket.send(data_cmd.encode())
print('C:', data_cmd, end='')
recv4 = clientesocket.recv(1024).decode()
print('S:', recv4, end='')
if recv4[:3] != '354':
    raise Exception(f'Error DATA: {recv4[:3]}')

#Lineas de header y el cuerpo de mail:
mensaje = msg_header + '\r\n' + msg_body + '\r\n' + msg_end

clientesocket.send(mensaje.encode())
print('C : enviando header, body y finalizando con .' )

recv5= clientesocket.recv(1024).decode()
print('S:', recv5, end='')
if recv5[:3] != '250':
    raise Exception(f'Error al enviar contenido: {recv5[:3]}')

# ─── 4. FINALIZAR CONEXIÓN SMTP ───────────────────────────────────────────────────────────────

# QUIT finaliza la sesión SMTP de forma correcta.
# El servidor responde con código 221 antes de cerrar la conexión.
quit_cmd= 'QUIT\r\n'
clientesocket.send(quit_cmd.encode())
print('C:',quit_cmd, end='')

recv6= clientesocket.recv(1024).decode()
print('S:', recv6, end='')
if recv6[:3] != '221':
    raise Exception(f'Error QUIT: {recv6[:3]}')

# ─── 5. CERRAR CONEXIÓN TCP ───────────────────────────────────────────────────────
# COMPLETAR: Cerrar el socket.
# Se libera el socket TCP y se finaliza la comunicación.
clientesocket.close()
print('\n[OK] Sesión SMTP finalizada correctamente.')
