dict={
  "name":"sunidhi",
  "marks":40,
  "rollno":"25"
}
#methods
print(dict.items())
print(dict.keys())#prints the keys of dictioanry
dict.update({"name":"harry"})
print(dict)
print(dict.get("name"))#key doesnt exit we get none
print(dict["name"])#here we get error