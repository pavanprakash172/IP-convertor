class Conversion():
    def __init__(self):
        self.list=[128,64,32,16,8,4,2,1]
        self.f=int(input("if u want to convert IPv4 to binary enter 1 .\n if i u want to convert binary to IPv4 enter 2.\n"))
        if self.f==1:
            self.address = str(input("enter the IP address u want to convert:"))
        if self.f==2:
            self.binary = str(input("enter the Binary u want to convert:"))

    def IPv4(self):
        Ipv4=self.address.split(".")
        result = []
        for i in Ipv4:
            number=int(i)
            binary=[]
            for j in self.list:
                if number>= j:
                    number=number - j
                    binary.append(1)
                else:
                    binary.append(0)
            result.append("".join(map(str, binary)))    
                
        print(".".join(result))    

    def Binary(self):
        biny=self.binary.split(".")
        result = []
        for i in biny:
            ipv4=0
            for j in range(len(i)):
                if int(i[j])==1:
                    ipv4=ipv4+self.list[j]
            result.append(str(ipv4))

        print(".".join(result))            




obj=Conversion() 
if obj.f==1:
    obj.IPv4()
if obj.f==2:
    obj.Binary()
