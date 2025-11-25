def get_top_n_frequent(items, n):
    unique_items = []
    counts = []


    for i in items:
        if i not in unique_items:
            unique_items.append(i)

 
    for j in unique_items:
        freq = items.count(j)
        counts.append(freq)


    for a in range(len(unique_items)):
        for b in range(a + 1, len(unique_items)):
        
            if counts[a] < counts[b]:
                counts[a], counts[b] = counts[b], counts[a]
                unique_items[a], unique_items[b] = unique_items[b], unique_items[a]
            
            elif counts[a] == counts[b] and unique_items[a] > unique_items[b]:
                unique_items[a], unique_items[b] = unique_items[b], unique_items[a]

    
    return unique_items[:n]


items = ['code','sleep','eat','code','repeat','eat','code','sleep']
n = 5

print(get_top_n_frequent(items, n))