PCAP Analyzer (Packetscope)



# Implement schedule
1. Create working cmd line parser [DONE]
2. ensure main.py interactive works as intended and handles correctly [DONE]
3. ensure main.py instantiates one engine instance to be reused in the other interfaces [DONE]
4. Design main.py to accept modes (stream/memory) [DONE]


5. implement -out in all UIs
6. create alternative CLI view that is not reliant on json conversion to text
7. Implement stats analyzer
8. Implement flows analyzer


# original test cmd
python3.10.exe .\main.py interactive ./example_pcaps/http_witp_jpegs.cap


# stretch goals
1. autocomplete tabbing in CLI