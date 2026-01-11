def saying_hello_2_times():
    saying = input("say 2 times 'hello': ")
    words = saying.split()
    if words.count("hello") == 2:
      print("correct")
    else:
      print("incorrect")