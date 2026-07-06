def show():

    print()
    print("MicroPortsInfo")
    print("="*40)

    ports = {
        20:"FTP Data",
        21:"FTP",
        22:"SSH",
        23:"Telnet",
        25:"SMTP",
        53:"DNS",
        80:"HTTP",
        110:"POP3",
        143:"IMAP",
        443:"HTTPS",
        3389:"RDP"
    }

    for port,name in ports.items():
        print(f"{port:<6} {name}")
