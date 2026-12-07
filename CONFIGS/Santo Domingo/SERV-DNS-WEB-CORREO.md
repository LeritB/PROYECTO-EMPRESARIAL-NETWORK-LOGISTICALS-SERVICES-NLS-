# SERV-DNS-WEB-CORREO

eth1 · 172.16.29.38/30 · siguiente salto interno 172.16.29.37. Desde La Romana se observó resolución de www.nls.com.do. El correo cuenta con una prueba local. Los bloques recogen la configuración prevista; falta cotejar los archivos activos.

## Zona nls.com.do

```text
$TTL 300
@ IN SOA ns1.nls.com.do. admin.nls.com.do. (
 2026120601 3600 900 604800 300 )
@ IN NS ns1.nls.com.do.
@ IN A 172.16.29.38
@ IN MX 10 mail.nls.com.do.
ns1 IN A 172.16.29.38
dns IN A 172.16.29.38
www IN A 172.16.29.38
mail IN A 172.16.29.38
dhcp IN A 172.16.29.34
radius IN A 172.16.29.42
ntp IN A 172.16.29.42
```

## BIND · zona local

```text
zone "nls.com.do" {
 type master;
 file "/etc/bind/db.nls.com.do";
};
```

## Apache · sitio web

```text
<VirtualHost *:80>
 ServerName www.nls.com.do
 ServerAlias nls.com.do
 DocumentRoot /var/www/html
 ErrorLog ${APACHE_LOG_DIR}/nls-error.log
 CustomLog ${APACHE_LOG_DIR}/nls-access.log combined
 <Directory /var/www/html>
  Require all granted
 </Directory>
</VirtualHost>
```

## Postfix · parámetros

```text
myhostname = mail.nls.com.do
mydomain = nls.com.do
myorigin = $mydomain
inet_interfaces = all
inet_protocols = ipv4
mydestination = $myhostname, localhost.$mydomain, localhost, $mydomain
mynetworks = 127.0.0.0/8
home_mailbox = Maildir/
smtpd_sasl_type = dovecot
smtpd_sasl_path = private/auth
smtpd_sasl_auth_enable = yes
smtpd_tls_security_level = may
smtpd_tls_auth_only = yes
smtpd_relay_restrictions = permit_mynetworks, permit_sasl_authenticated, reject_unauth_destination
```

## Postfix · submission

```text
submission inet n - y - - smtpd
 -o syslog_name=postfix/submission
 -o smtpd_tls_security_level=encrypt
 -o smtpd_sasl_auth_enable=yes
 -o smtpd_relay_restrictions=permit_sasl_authenticated,reject
 -o smtpd_recipient_restrictions=permit_sasl_authenticated,reject
```

## Dovecot

```text
mail_location = maildir:~/Maildir
protocols = imap
auth_mechanisms = plain login
disable_plaintext_auth = yes
ssl = required
service auth {
 unix_listener /var/spool/postfix/private/auth {
  mode = 0660
  user = postfix
  group = postfix
 }
}
```
