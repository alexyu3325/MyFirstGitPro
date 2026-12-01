class Reserve:
    def __init__(self,data):
        self.data=data
        self.index=len(data)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index==0:
            raise StopIteration
        self.index=self.index-1
        return self.data[self.index]




rev=Reserve("abcde")
#iter(rev)

for char in rev:
    print(char)