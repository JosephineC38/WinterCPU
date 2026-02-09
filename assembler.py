printStr = ""
isData = False
count = 0
#what if mor than right?

with open("instruct.txt", "r") as input:
    with open("instructMem.txt", "w") as insOutput, open("dataMem.txt", "w") as dataOutput:   
      for line in input:
          if line.strip() == ".text":
              insOutput.write("v3.0 hex words addressed\n")
          elif line.strip() == ".data":
              dataOutput.write("v3.0 hex words addressed\n")
              isData = True
              count = 0
          elif line.strip() == "":
              print("Write to dataMem.txt")
              
          #Writing to dataMem.txt
          elif isData == True:
              printStr = format(int(line), "02b")
              printStr = hex(int(printStr, 2))[2:]
              printStr += " "

              #Go to next line
              if count % 16 == 0:
                if count == 0:
                   dataOutput.write("00: ")
                else:
                    strCount = hex(int(count))[2:]
                    dataOutput.write("\n" + str(strCount) + ": ")
              dataOutput.write(printStr)
              printStr = ""
              count += 1

          #Writing to instructMem.txt
          else:
              data = line.split()
                
              #Find which instruction it is
              if data[0] == "ADD":
                  printStr += "00"
              elif data[0] == "SUB":
                  printStr += "01"
              elif data[0] == "LDR":
                  printStr += "10"
              elif data[0] == "STR":
                  printStr += "11"
              input = format(int(data[1][1]), "02b")
              printStr += input

              input = format(int(data[2][1]), "02b")
              printStr += input

              input = format(int(data[3][1]), "02b")
              printStr += input

              #Convert to hexademical
              printStr = hex(int(printStr, 2))[2:]
              
              printStr += " "

              #Go to next line
              if count % 16 == 0:
                  if count == 0:
                      insOutput.write("00: ")
                  else:
                      strCount = hex(int(count))[2:]
                      insOutput.write("\n" + str(strCount) + ": ")
              insOutput.write(printStr)
              printStr = ""
              count += 1
print("Files created")

