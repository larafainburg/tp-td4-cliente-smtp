# Cliente SMTP avanzado: STARTTLS + AUTH LOGIN (Base64)
# Cliente SMTP seguro
# RESTRICCIÓN: Prohibido usar smtplib. Se permite: socket, ssl, base64, os.

from socket import *
import ssl
import base64
import os

# DATOS DE CONEXIÓN
# COMPLETAR
# Completar con el servidor de correo real (p.ej. smtp.dominio.edu.ar)
MAIL_SERVER = 'smtp.gmail.com'
SMTP_PORT   = 587 #puerto de gmail 

# Se obtiene el usuario y la contraseña desde variables de entorno.
# Esto evita almacenar credenciales sensibles dentro del código fuente.
FROM_ADDR = os.environ.get('SMTP_USER', 'leisguadalupe379@gmail.com')
PASSWORD  = os.environ.get('SMTP_PASS', '') 
TO_ADDR   = 'guadalupe.leis@gmail.com' 

if not PASSWORD:
    raise EnvironmentError('Definir SMTP_PASS en variables de entorno.')

# Cabeceras y cuerpo del mensaje
msg_header = f'From: {FROM_ADDR}\r\nTo: {TO_ADDR}\r\nSubject: Prueba de correo\r\n\r\n'
msg_body   = 'Hola como estas? Prueba con TLS\r\n'
msg_end    = '.\r\n'

# 1. CREAR SOCKET TCP Y CONECTAR AL SERVIDOR
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((MAIL_SERVER, SMTP_PORT))

# Leer respuesta de bienvenida — debe comenzar con '220'
recv = clientSocket.recv(1024).decode()
print('S:', recv, end='')
if recv[:3] != '220':
    raise Exception(f'Banner inesperado: {recv}')

# ─── 2. EHLO (Extended HELO) ────────────────────────────────────────────
# EHLO reemplaza a HELO y permite consultar las extensiones SMTP
# soportadas por el servidor, como STARTTLS y AUTH LOGIN.
# COMPLETAR: Enviar 'EHLO localhost\r\n' y leer la respuesta ('250').
ehlo_cmd = 'EHLO cliente.ejemplo.com\r\n'
clientSocket.send(ehlo_cmd.encode())
print('C:', ehlo_cmd, end='')
recv1 = clientSocket.recv(1024).decode()
print('S:', recv1, end='')
if recv1[:3] != '250':
    raise Exception(f'Error EHLO: {recv1[:3]}')

# ─── 3. STARTTLS ─────────────────────────────────────────────────────────
# Solicita al servidor iniciar una conexión cifrada mediante TLS.
# Si el servidor responde con 220, es posible comenzar la negociación TLS.
# COMPLETAR: Enviar el comando 'STARTTLS\r\n' y leer la respuesta ('220 Ready to start TLS').
starttls_cmd = 'STARTTLS\r\n'
clientSocket.send(starttls_cmd.encode())
print('C:', starttls_cmd, end='')
recv2 = clientSocket.recv(1024).decode()
print('S:', recv2, end='')
if recv2[:3] != '220':
    raise Exception(f'Error STARTTLS: {recv2[:3]}')

# ─── 4. ENVOLVER SOCKET CON SSL/TLS ─────────────────────────────────────
# COMPLETAR: Crear un ssl.SSLContext con protocolo TLS cliente.
# COMPLETAR: Usar context.wrap_socket() sobre clientSocket,
#       indicando server_hostname=MAIL_SERVER.
#       Asignar el resultado a tlsSocket.
# Se crea un contexto TLS para cliente.
# Luego se envuelve el socket TCP existente para cifrar
# toda la comunicación posterior entre cliente y servidor.
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.load_default_certs()
tlsSocket = context.wrap_socket(clientSocket, server_hostname=MAIL_SERVER)

# ─── 5. EHLO NUEVAMENTE (sobre canal cifrado) ───────────────────────────
# RFC 3207 exige re-enviar EHLO tras establecer TLS.
# COMPLETAR: Enviar EHLO nuevamente usando tlsSocket.
# Luego de establecer TLS es obligatorio volver a enviar EHLO.
# Esto permite reiniciar la negociación SMTP dentro del canal cifrado.
ehlo_cmd2 = 'EHLO cliente.ejemplo.com\r\n'
tlsSocket.send(ehlo_cmd2.encode())
print('C:', ehlo_cmd2, end='')
recv3 = tlsSocket.recv(1024).decode()
print('S:', recv3, end='')
if recv3[:3] != '250':
    raise Exception(f'Error EHLO post-STARTTLS: {recv3[:3]}')

# ─── 6. AUTH LOGIN ──────────────────────────────────────────────────────
# Autenticación mediante usuario y contraseña codificados en Base64.
# COMPLETAR: Enviar 'AUTH LOGIN\r\n' por tlsSocket.
# COMPLETAR: El servidor responde '334' solicitando el usuario en Base64.
#       Codificar FROM_ADDR en Base64 y enviarlo.
# COMPLETAR: El servidor responde '334' solicitando la contraseña en Base64.
#       Codificar PASSWORD en Base64 y enviarlo.
# COMPLETAR: Verificar respuesta '235' (autenticación exitosa).
# Pista: base64.b64encode(string.encode()).decode() + '\r\n'

# AUTH LOGIN inicia el proceso de autenticación SMTP.
# El servidor solicitará usuario y contraseña codificados en Base64.
auth_cmd = 'AUTH LOGIN\r\n'
tlsSocket.send(auth_cmd.encode())
print('C:', auth_cmd, end='')
recv4 = tlsSocket.recv(1024).decode()
print('S:', recv4, end='')
if recv4[:3] != '334':
    raise Exception(f'Error AUTH LOGIN: {recv4[:3]}')
# Codificación del usuario en Base64 antes de enviarlo al servidor.
user_b64 = base64.b64encode(FROM_ADDR.encode()).decode() + '\r\n'
tlsSocket.send(user_b64.encode())
print('C:', user_b64, end='')
recv5 = tlsSocket.recv(1024).decode()
print('S:', recv5, end='')
if recv5[:3] != '334':
    raise Exception(f'Error usuario AUTH LOGIN: {recv5[:3]}')
# Codificación de la contraseña en Base64.
# No se imprime la contraseña real por motivos de seguridad.
pass_b64 = base64.b64encode(PASSWORD.encode()).decode() + '\r\n'
tlsSocket.send(pass_b64.encode())
print('C: [PASSWORD EN BASE64]\r\n', end='') # No imprimir la contraseña real
recv6 = tlsSocket.recv(1024).decode()
print('S:', recv6, end='')
if recv6[:3] != '235':
    raise Exception(f'Error autenticación: {recv6[:3]}')  
# Si el servidor responde con 235, la autenticación fue exitosa
# y el cliente puede continuar con el envío del correo.  


# ─── 7. COMPLETAR EL ENVIO DEL RESTO DE COMANDOS: MAIL FROM, RCPT TO, DATA, CUERPO, QUIT ───────────────────
# COMPLETAR: Completar igual que en SMTPClient_base.py,
#       pero usando tlsSocket en lugar de clientSocket.
# ─── MAIL FROM ──────────────────────────────────────────────────────────
mail_from_cmd = 'MAIL FROM:<' + FROM_ADDR + '>\r\n'
tlsSocket.send(mail_from_cmd.encode())
print('C:', mail_from_cmd, end='')
recv7 = tlsSocket.recv(1024).decode()
print('S:', recv7, end='')
if recv7[:3] != '250':
    raise Exception(f'Error MAIL FROM: {recv7[:3]}')

# ─── RCPT TO ────────────────────────────────────────────────────────────
rcpt_to_cmd = 'RCPT TO:<' + TO_ADDR + '>\r\n'
tlsSocket.send(rcpt_to_cmd.encode())
print('C:', rcpt_to_cmd, end='')
recv8 = tlsSocket.recv(1024).decode()
print('S:', recv8, end='')
if recv8[:3] != '250':
    raise Exception(f'Error RCPT TO: {recv8[:3]}')

# ─── DATA ───────────────────────────────────────────────────────────────
data_cmd = 'DATA\r\n'
tlsSocket.send(data_cmd.encode())
print('C:', data_cmd, end='')
recv9 = tlsSocket.recv(1024).decode()
print('S:', recv9, end='')
if recv9[:3] != '354':
    raise Exception(f'Error DATA: {recv9[:3]}')

# Enviar cabeceras + cuerpo + punto final
message = msg_header + msg_body + msg_end
tlsSocket.send(message.encode())
print('C:', message, end='')
recv10 = tlsSocket.recv(1024).decode()
print('S:', recv10, end='')
if recv10[:3] != '250':
    raise Exception(f'Error al enviar mensaje: {recv10[:3]}')

# ─── QUIT ───────────────────────────────────────────────────────────────
quit_cmd = 'QUIT\r\n'
tlsSocket.send(quit_cmd.encode())
print('C:', quit_cmd, end='')
recv11 = tlsSocket.recv(1024).decode()
print('S:', recv11, end='')
if recv11[:3] != '221':
    raise Exception(f'Error QUIT: {recv11[:3]}')

# ─── 8. CERRAR CONEXIÓN TLS ───────────────────────────────────────────────────────
# COMPLETAR: Cerrar el socket.
# Cierre ordenado de la sesión SMTP.
# Luego se libera el socket TLS.
tlsSocket.close()
print('\n[OK] Correo enviado con cifrado TLS.')
