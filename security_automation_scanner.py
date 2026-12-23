failures = {} #dictionary: IP address -> number of failed logins

#open and inspect the file
with open("auth.log") as file:
    for line in file:
        if "Failed password" in line:
            words = line.split() #splits line into words
            position = words.index("from") #find where the word "from" is
            ip = words[position + 1] #IP address

            if ip not in failures:
                failures[ip] = 0    #first time seeing the IP
            failures[ip] = failures[ip] + 1
            
            
#if the number of failed logins exceeds/is equal to 3 -> print message
for ip in failures:
    if failures[ip] >=3:
        print("Suspicious IP: ", ip, "\nNumber of Failed Logins: ", failures[ip])