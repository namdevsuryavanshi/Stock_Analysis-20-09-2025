import http.client
import mimetypes

conn = http.client.HTTPSConnection(
    "apiconnect.angelone.in"
    )

print("Connn " , conn)

#public ip 119.82.120.234
# client local ip 192.168.137.1
#mac address BA-E4-15-91-57-3B 
payload = ''
headers = {
  'Authorization': 'eyJhbGciOiJIUzUxMiJ9.eyJ1c2VybmFtZSI6Ik41MTk3MDg3MSIsInJvbGVzIjowLCJ1c2VydHlwZSI6IlVTRVIiLCJ0b2tlbiI6ImV5SmhiR2NpT2lKU1V6STFOaUlzSW5SNWNDSTZJa3BYVkNKOS5leUoxYzJWeVgzUjVjR1VpT2lKamJHbGxiblFpTENKMGIydGxibDkwZVhCbElqb2lkSEpoWkdWZllXTmpaWE56WDNSdmEyVnVJaXdpWjIxZmFXUWlPakV4TENKemIzVnlZMlVpT2lJeklpd2laR1YyYVdObFgybGtJam9pWkRKalpXTTVNMkV0TkRkaU9DMHpabVV3TFRsaFlqRXRNelEyTUdRM00yWmpNVFUxSWl3aWEybGtJam9pZEhKaFpHVmZhMlY1WDNZeElpd2liMjF1WlcxaGJtRm5aWEpwWkNJNk1URXNJbkJ5YjJSMVkzUnpJanA3SW1SbGJXRjBJanA3SW5OMFlYUjFjeUk2SW1GamRHbDJaU0o5TENKdFppSTZleUp6ZEdGMGRYTWlPaUpoWTNScGRtVWlmWDBzSW1semN5STZJblJ5WVdSbFgyeHZaMmx1WDNObGNuWnBZMlVpTENKemRXSWlPaUpPTlRFNU56QTROekVpTENKbGVIQWlPakUzTXpnMk1EWXlPRElzSW01aVppSTZNVGN6T0RVeE9UY3dNaXdpYVdGMElqb3hOek00TlRFNU56QXlMQ0pxZEdraU9pSTFOV1F3WkdSbU9TMDFZalppTFRRMk1XTXRPREF5WWkweE5qaGpOekZoTUdObE5qUWlMQ0pVYjJ0bGJpSTZJaUo5Llh0ZE4wbjNBckRJc0JHNklwZTc5TTlWS0pTZjBJaXhkWmpnWE5zZFU3dENjMXNoOVo1WHJlcHlTRndvVWlidWs3d0VFRUpzZXdKUXdxb1haTXBxRUVkRlFZX0g1WG1UTzNzSndsVU9mekRLaXJNOWdBQW9MR1lrSkZPSklMdG1FQW9UUnU1TFlETDkwa1RkTzZOWmkyNFNjNk9Bblp1VE9jUVhXZF9vdFViMCIsIkFQSS1LRVkiOiJ1dkFtblpYciIsImlhdCI6MTczODUxOTg4MiwiZXhwIjoxNzM4NjA2MjgyfQ.ho2uU9HgQXc3JruqXeDqnbuokpPLbea08Ol6LaL-Hj5-e2lSKsQip9ZWK9x3HdbRz4T_w4_caSISJAcjXxdVcQ',
  'Content-Type': 'application/json',
  'Accept': 'application/json',
  'X-UserType': 'USER',
  'X-SourceID': 'WEB',
  'X-ClientLocalIP': '192.168.137.1',  
  'X-ClientPublicIP': '119.82.120.234',
  'X-MACAddress': 'BA-E4-15-91-57-3B',
  'X-PrivateKey': 'uvAmnZXr'
}
conn.request("GET", 
"/rest/secure/angelbroking/portfolio/v1/getAllHolding", 
payload, 
headers)

res = conn.getresponse()
data = res.read()
print(data.decode("utf-8"))