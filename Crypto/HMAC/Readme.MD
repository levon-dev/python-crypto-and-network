PS C:\Users\User\Downloads\CyberSecurityHomework\python-crypto-and-network\Crypto\HMAC> python HMAC_client.py
Server answered: Please provide me a comma-separated message,hmac
I send message 'Hello from Levon' with HMAC '03238710701b33e03a73ecd9564027adff1ce6b99efed654dd762f0889329bde' based on password 'supersecret'
Access granted!
PS C:\Users\User\Downloads\CyberSecurityHomework\python-crypto-and-network\Crypto\HMAC>

PS C:\Users\User\Downloads\CyberSecurityHomework\python-crypto-and-network\Crypto\HMAC> python HMAC_server.py
Server started!
Got new message 'Hello from Levon' with HMAC '03238710701b33e03a73ecd9564027adff1ce6b99efed654dd762f0889329bde'
Will compare client_HMAC '03238710701b33e03a73ecd9564027adff1ce6b99efed654dd762f0889329bde' and server_side_HMAC '03238710701b33e03a73ecd9564027adff1ce6b99efed654dd762f0889329bde' with shared_key 'supersecret'
Access granted!
