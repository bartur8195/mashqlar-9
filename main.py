matn = input("Matn kiriting: ")
unli = "aeiouo‘"

sanoq = 0

for harf in matn.lower():
    if harf in unli:
        sanoq += 1

print("Unli harflar soni:", sanoq)
