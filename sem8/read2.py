a = input()
def reading(filex):
	records = []
	with open(filex, "r") as file:
        	for line in file:
                	line = line.strip()

                	if line.startswith(">"):
                        	record = {
                                	"metadata": line[1:],
                                	"data": ""
                        	}

                        	records.append(record)
                	else:
                        	records[-1]["data"] += line
	return records

b = reading(a)

def gc_percentage(seq):
	dna = []
	for record1 in seq:
		dna_str = record1["data"]
		dna.append(dna_str)


	for string in dna:
		g = string.count("G")
		c = string.count("C")
		l = len(string)

		gc = (g + c)*100/l

		print("Процент GC:", gc)

gc_percentage(b)


c = input()

def finding_motive(seq, motive):
    dna = []
    for record1 in seq:
        dna_str = record1["data"]
        dna.append(dna_str)
        
    e = enumerate(dna)
    ids = []
    for id, value in e:
        if motive in value:
            coordinate = []
            pos = 0
            temp_str = value
            total = value.count(motive)
            
            for i in range(total):
                
                x = temp_str.find(motive) 
                coordinate.append(x + pos)
                
                shift = x + 1
                temp_str = temp_str[shift:]
                pos += shift
                
            ids.append({
                "sequence_id": id,
                "count": total,
                "coordinates": coordinate
            })
            
    return ids

d = finding_motive(b, c)
print(d)
