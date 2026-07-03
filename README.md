# Cliente SMTP en Python

Implementación de un cliente SMTP desarrollada desde cero utilizando sockets TCP en Python, sin utilizar la biblioteca `smtplib`.
Comprender el funcionamiento interno del protocolo SMTP, tanto en su versión básica como utilizando mecanismos de seguridad mediante **STARTTLS** y **AUTH LOGIN**.

## Características

- Implementación del protocolo SMTP utilizando sockets TCP.
- Intercambio manual de comandos SMTP.
- Envío de correos electrónicos.
- Soporte para:
  - HELO / EHLO
  - MAIL FROM
  - RCPT TO
  - DATA
  - QUIT
- Implementación de STARTTLS para cifrar la comunicación.
- Autenticación mediante AUTH LOGIN.
- Compatibilidad con servidores SMTP como Gmail.
- Uso de variables de entorno para almacenar credenciales.
- No utiliza la biblioteca `smtplib`.


> **Importante:** En Gmail se debe utilizar una **Contraseña de Aplicación (App Password)** y no la contraseña habitual de la cuenta.

## Objetivos del proyecto

Este trabajo permitió poner en práctica los siguientes conceptos:
- Programación con sockets TCP.
- Funcionamiento del protocolo SMTP.
- Handshake SMTP.
- Códigos de respuesta del servidor.
- Cifrado mediante TLS.
- Comando STARTTLS.
- Autenticación AUTH LOGIN.
- Codificación Base64.
- Comunicación segura entre cliente y servidor.
