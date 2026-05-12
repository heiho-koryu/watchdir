import os, time

old = set(os.listdir('.'))

while True:
    time.sleep(3)
    new = set(os.listdir('.'))
    if added := new - old:
        print('Added  :', ' '.join(added))
    if removed := old - new:
        print('Removed  :', ' '.join(removed))

    old = new
         