// Question-1
// class Device {
//     constructor(brand) {
//         this.brand = brand;
//     }
// }
// class Smartphone extends Device {
//     constructor(brand,os) {
//         super(brand)
//         this.os = os;
        
//     }
//     info() {
//         console.log(`${this.brand} runs on ${this.os}`);
//     }
// }
// const s = new Smartphone("OnePlus", "Android");
// s.info();

// Question-2

// class Food {
//     constructor(name) {
//         this.name = name;
//     }
// }
// class Pizza extends Food {
//     constructor(name, size) {
//         super(name);
//         this.size = size;
//     }
//     order() {
//         console.log(`Ordered ${this.size} ${this.name}`);
//     }
// }
// const p = new Pizza("Margherita", "Large");
// p.order();

// Question-3
// class Course{
//     constructor(title,duration){
//         this.title=title
//         this.duration=duration
//     }
// }
// class OnlineCourse extends Course{
//     constructor(title,duration,platform){
//         super(title,duration)
//         this.platform=platform
//     }   
//     showCourseInfo(){
//         console.log(`${this.title} and duration of course ${this.duration}h, platform ${this.platform}`)
//     }
// }

// let course1 = new OnlineCourse("CSS",2,"online")
// course1.showCourseInfo()

// Question-4
// class VehiclePart{
//     constructor(partName,cost){
//         this.partName=partName;
//         this.cost=cost
//     }
// }

// class Engine extends VehiclePart{
//     constructor(partName,cost,horsePower){
//         super(partName,cost)
//         this.horsePower=horsePower
//     }
// }

// let vechile = new Engine("Tata",12000,20)
// console.log(vechile.partName)
// console.log(vechile.cost)
// console.log(vechile.horsePower)
