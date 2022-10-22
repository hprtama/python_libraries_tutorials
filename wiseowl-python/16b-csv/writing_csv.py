import csv

# open file for writing
with open(r"./cats.txt","w") as cat_file:

    # create CSV writer
    writer = csv.writer(cat_file)

    # write out the header
    writer.writerow(["Cat Name", "Color", "Date of Birth"])

    # write out the cats
    writer.writerow(["'Annie'", "Tortoiseshell", "2019-08-15"])
    writer.writerow(["'Neo'", "Black and white", "2019-08-15"])

# finished!
print("That's it!")