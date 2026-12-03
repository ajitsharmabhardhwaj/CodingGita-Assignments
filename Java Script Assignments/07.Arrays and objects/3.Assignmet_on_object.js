// Section-1
// Question-1
// const book = {
//     title : "Wings of Fire",
//     author : "APJ Abdul",
//     pages : 500
// }
// console.log(book)

// Question-2
// const object = {
//     string : "hlo Everyone",
//     number : 200,
//     isTrue : true
// }
// console.log(object)

// Question-3
// const person = {
//     name : "Hari",
//     phoneNo : 123654,
//     isPresent : true,
//     skill : ["html","css","js"],
//     compenyInfo: {
//         compName : "Dell",
//         salary : 25000,
//     }
// }
// console.log(person)

// Question-4
// const person = {
//     name : "Lakshya",
//     number : 1236547895,
//     isPresent : true,
//     skill : ["css","html","css"],
//     info:{
//         class : 3,
//         salary : 2500,
//         company : "vivo"
//     },
//     personInfo(){
//         return this.name+" is have this skill "+this.skill
        
//     }
// }
// console.log(person)
// console.log(person.personInfo())

// Question-5
// const student ={
//     name : "Antim",
//     city : "Karnal",
//     studentInfo(){
//         return "My name is "+this.name+". I am from "+this.city
//     }
// }
// console.log(student.studentInfo())

// Section-2
// Question-1

// const profile = {
//     name : "Rahul",
//     age : 20,
//     city : "Delhi"
// }

// Question-2
// const product = {
//     name : "Amul Cool",
//     price : 20,
//     possibleAvailability : true
// }

// Question-3
// const carInfo = {}
// carInfo.name = "Vector"
// carInfo.model = 2021
// carInfo.prise = 250000
// carInfo.city = "Amala"
// carInfo.owner = "Mohit"
// console.log(carInfo)

// section-3
// Question-1
// const student = {
//     name : "Lakshya",
//     age : 25,
//     collage : "ABS collage"
// }

// Question-2
// const newObject = {}
// newObject.name = 'Hari'
// newObject.class = 12
// newObject.gender="Mail"
// console.log(newObject)

// Question-3

// function Car(brand,model){
//     this.brand = brand
//     this.model = model
// }
// let car1 = new Car("Toyota", "Corolla");
// let car2 = new Car("Honda", "Civic");


// console.log(car1);
// console.log(car2);

// Question-4

// function employee(name,isPresent){
//     this.name = name 
//     this.isPresent = isPresent
// }
// let employee1 = new employee("Antim","css")
// let employee2 = new employee("lakshya","html")
// console.log(employee1)
// console.log(employee2)

// Question-5
// function students(name,age){
//     this.name = name 
//     this.age = age 
// }
// let student1 = new students("lakshya",25)
// let student2 = new students("Antim",26)

// let student = [student1,student2]
// console.log(student)

// Section-4

// Question-1
// const student = {
//     name : "lakshya",
//     age : 18
// }
// console.log(student.name)
// console.log(student.age)

// Question-2
// const info = {
//     name : "lakshya",
//     "Is present " : "Yes"
// }
// console.log(info["name"])
// console.log(info["Is present "])

// Question-3
// const profile = {
//     "My Name is" : "lakshya"
// }
// let key = profile["My Name is"]
// console.log(key)

// Question-4
// const profile = {
//     name : "Aman",
//     age : 20,
//     city : "ashand",
//     "Phone number " : 1236547895,
//     "Is present" : false
// }
// console.log(profile.name)
// console.log(profile.age)
// console.log(profile.city)
// console.log(profile["Phone number "])
// console.log(profile["Is present"])

// Question-5
// const object = {
//     name : "Ram"
// }
// let key = object["name"] 
// console.log(key)
// console.log(object.name)

// Section-5

// Questionn-1
// const profile = {
//     name : "lakshya",
//     age : 22
// }
// profile.course = "CSE"
// console.log(profile)

// Question-2
// const employee = {
//     name : "Ram"
// }
// employee["Is present"] = true
// console.log(employee) 

// Question-3
// const object = {}
// object.name = "lakshya"
// object.class = 12
// object.age = 25
// object.isPresent = true
// console.log(object)

// Question-4
// const student = {}
// student.name = "Hari"
// student.age = 25
// student["is present "] = true
// console.log(student)

// Question-5
// const profile = {}
// profile.name = 'lakshya'
// profile.age = 15
// profile["Is online"] ="yes"
// profile["Is present"] = false
// console.log(profile)

// section-6
// Question-1
// const student = {
//     age : 25
// }
// student.age = 12
// console.log(student)

// Question-2

// const student = {
//     age : 25,
//     "Is name" : "lakshya"
// }
// student.age = 26
// student["Is name"] = "Antim"
// console.log(student)

// Question-3

// const student = {
//     age : 12,
//     class : 12
// }
// console.log(student)
// student.age = 13
// student.class = 11
// console.log(student)

// Question-4

// const object = {
//     number : 52
// }
// console.log(object)
// object.number = "25"
// console.log(object)

// Question-5

// let student = {
//     name: "Raman",
//     age: 18,
//     grade: "A"
// };

// console.log("Before Update:");
// console.log(student);

// let newName = "Rahul";
// let newAge = 19;
// let newGrade = "B";

// student.name = newName;
// student.age = newAge;
// student.grade = newGrade;

// console.log("After Update:");
// console.log(student);

// section-7

// Question-1
// const student = {
//     name : "Lakshya",
//     age : 19,
//     course : "CSE"
// }
// delete student.course
// console.log(student)

// Question-2
// const student = {
//     name : "Lakshya",
//     age : 19,
//     course : "CSE"
// }
// delete student.class
// console.log(student) 

// Question-3 

// const profile = {
//     name : "lakshya",
//     age : 24,
//     isPresent : true,
//     skill : ["HTML","css","js"]
// }
// delete profile.name
// delete profile.skill
// console.log(profile)

// Question-4

// const object = {
//     name : "ansgja",
//     age  : 25
// }
// delete object.name
// console.log(object.name)

// Question-5
// const profile = {
//     name : "lakshya",
//     age : 24,
//     isPresent : true,
//     skill : ["HTML","css","js"]
// }
// delete profile.name
// console.log(profile.name)

// section-8

// Question-1
// const object = {
//     arr : ["Lakshya",225,true]
// }
// console.log(object.arr[1])

// Question-2
// const student = {
//     profile : {
//         name : "Antim",
//         class : 12,
//         rollNo :  14
//     }
// }
// console.log(student.profile.name)

// Question-3
// const product = {
//     color : ["Red","Pink","Green"],
//     manufacturer : {
//         productBy : "Doms",
//         date : "12/12/25",
//     }
// }
// console.log(product.color[1])
// console.log(product.manufacturer.date)

// Question-4
// const profile = {
//     name : "Antim",
//     age : 20,
//     profileInfo : function(){
//         return "Hello My name is "+this.name+". I am "+this.age+" year old."
//     } 
// }

// console.log(profile.profileInfo())

// Question-5

// const object = {
//     string : "Hello Everyone",
//     number : 15236,
//     nestedObject : {
//         name : "Antim",
//         age : 20
//     },
//     array : ["Lakshman",11236,true],
//     objectInfo : function(){
//         return this.string+" is a string"+this.number+" is a number "+this.nestedObject+"is a nested object"+this.array+" is array."
//     }
// }
// console.log(object.string)
// console.log(object.number)
// console.log(object.nestedObject)
// console.log(object.array)
// console.log(object.objectInfo())

// section-9

// Question-1
// const object = {
//     message : function(){
//         return "Hello Everyone"
//     }
// }
// console.log(object.message())

// Question-2
// const student = {
//     name : "Antim",
//     studentInfo : function(){
//         return this.name+" is my name "
//     }
// }
// console.log(student.studentInfo())

// Question-3
// const student = {
//     name : "Lakshya",
//     marks : 225,
//     getDetails : function(){
//         return this.name+" is my name. my marks is "+this.marks 
//     }
// }
// console.log(student.getDetails())

// Question-4
// const student = {
//     marks : 30,
//     result : function(){
//         if(this.marks>=40){
//             return "Pass" 
//         }else{
//             return "Fail"
//         }
//     }
// }
// console.log(student.result())

// section-10

// Question-1
// const object = {
//     name : "Lakshya",
//     number : 126,
//     address : "safidon",
//     pin : 126112
// }
// for(const key in object){
//     console.log(key)
// }

// Question-2
// const object = {
//     name : "Lakshya",
//     number : 126,
//     address : "safidon",
//     pin : 126112
// }
// for(const key in object){
//     console.log(object[key])
// }

// Question-3
// const object = {
//     name : "Lakshya",
//     number : 126,
//     address : "safidon",
//     pin : 126112
// }
// for(const key in object){
//     console.log(key,":",object[key])
// }

// Question-4
// const object = {
//     name : "Lakshya",
//     number : 126,
//     address : "safidon",
//     pin : 126112
// }
// let count = 0
// for(const key in object){
//     count+=1
// }
// console.log(count)

// Question-5
// const object = {
//     name : "Lakshya",
//     number : 126,
//     address : "safidon",
//     pin : 126112
// }
// for(const key in object){
//     console.log(object[key].number)
//     console.log(object[key].pin)
// }























