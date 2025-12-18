def char_count(text):
    count_dict={}

    for ch in text:
        if ch in count_dict:
            count_dict[ch]+=1
        else:
            count_dict[ch]=1
    return count_dict
string="pythonfunctions"
result=char_count(string)
print("char count:",result)