def welcome():
    print("Hey you are welcome from harry")

print(__name__)                              #here, __name__ will be main itself
if __name__ == "__main__":                   #means, that it is being run from the original file itself so, it will run welcome(),, BUT if it is not being run from here(original file) then, dont run welcome and let user run it as per his convinience after importing
    welcome()


