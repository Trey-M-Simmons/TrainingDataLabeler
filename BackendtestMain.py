
import LabelerDataBase as DB
import LabelerBackend as LB
import PIL.Image
from random import randint


import LabelerBackend
def main():
    """
    db = DB.LabelerDataBase()
    db.setDataBaseDirect()

    directObj = LB.Directories()
    directObj.setOldDataDirect()

    rootGroup =  LB.Group(DB = db, directoryObj=directObj)
    rootGroup.initializeGroupTree()
    rootGroup.childGroups[0].loadGroupChildren()


    groupA = LB.Group(DB = db, directoryObj=directObj)
    groupA.loadGroupChildren()
    groupA.creator = ["example_creator", "DUED"]

    item1 = LB.Item(fileName="example2.jpg")
    groupA.addItem(item1)

    groupB = LB.Group(DB = db, directoryObj=directObj)
    groupB.loadGroupChildren()
    groupB.creator = ["example_creator2"]

    item2 = LB.Item(fileName="example3.jpg")
    groupB.addItem(item2)

    rootGroup.childGroups[1].addChildGroup(groupA)
    rootGroup.childGroups[1].addChildGroup(groupB)

    rootGroup.printGroupTree()

    db.writeGroups(rootGroup)"""

    originaImage = PIL.Image.open("/home/trey/Desktop/Personal/TrainingDataLabeler/Testimgs_restore/LARGE_DATASET/uni.png")
    for i in range(2000):
        newImage = originaImage.copy()
        newheight = randint(100, 800)
        newwidth = randint(100, 800)
        newImage = newImage.resize((newwidth, newheight))
        newImage.save(f"/home/trey/Desktop/Personal/TrainingDataLabeler/Testimgs_restore/LARGE_DATASET/uni_{i}.png")





    #rootGroup.printGroupTree()







if __name__ == "__main__":
    main()