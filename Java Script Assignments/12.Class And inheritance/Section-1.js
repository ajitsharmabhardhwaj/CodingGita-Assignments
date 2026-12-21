// Question-1
// class Laptop {
//     constructor(brand, ram) {
//         this.brand = brand;
//         this.ram = ram;
//     }
//     showSpecs() {
//         console.log(`Brand: ${this.brand}, RAM: ${this.ram}GB`);
//     }
// }
// const l1 = new Laptop("HP", 16);
// l1.showSpecs();

// Question-2
// class Temperature {
//     constructor(celsius) {
//         this.celsius = celsius;
//     }
//     toFahrenheit(){
//         return (this.celsius * 9/5) + 32;
//     }
// }
// const t = new Temperature(25);
// console.log(t.toFahrenheit());//77

// Question-3
// class MovieTicket{
//     constructor(movieName,seatNumber,price){
//         this.movieName=movieName
//         this.seatNumber=seatNumber
//         this.price=price
//     }
//     printTicket(){
//         console.log(`Welcome sir, your movie name is ${this.movieName}. & seat number is ${this.seatNumber} and price of ticket is ${this.price}`)
//     }
// }

// let s1 = new MovieTicket("Doomsday",22,300)
// s1.printTicket()

// Question-4
// class WaterBottle{
//     constructor(brand,capacityInLitres){
//         this.brand=brand;
//         this.capacityInLitres=capacityInLitres
//     }
//     isReusable(){
//         if (this.capacityInLitres>=1){
//             return true
//         }else{
//             return false
//         }
//     }
// }

// let bottle1 = new WaterBottle("Bislary",.4)
// let bottle2 = new WaterBottle("Bislary",6)
// console.log(bottle1.isReusable())
// console.log(bottle2.isReusable())

