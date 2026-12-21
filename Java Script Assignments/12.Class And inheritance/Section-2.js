// Question-1
// class Appliance {
//     constructor(name) {
//         this.name = name;
//     }
//     turnOn() {
//         console.log(`${this.name} is now ON`);
//     }
// }
// class Fan extends Appliance {
//     rotate() {
//         console.log(`${this.name} is rotating`);
//     }
// }
// const f = new Fan("lakshya");
// f.turnOn();
// f.rotate();

// Question-2
// class Instrument {
//     constructor(type) {
//         this.type = type;
//     }
// }
// class Guitar extends Instrument {
//     play() {
//         console.log(`Playing the ${this.type}`);
//     }
// }
// const g = new Guitar("Acoustic");
// g.play();// Playing the Acoustic
// console.log(g.type);// Acoustic

// Question-3
// class Furniture{
//     materialInfo(){
//         console.log("Made of wood")
//     }
// }

// class Chair extends Furniture{
//     hasArmrest(){
//         console.log("Made of Armrest")
//     }
// }

// let c = new Chair()
// c.materialInfo()
// c.hasArmrest()

// Question-4
// class Account{
//     constructor(username,email){
//         this.username=username
//         this.email=email
//     }
// }
// class PremiumAccount extends Account{
//     subscriptionPlan="Gold"
    
// }

// let obj = new PremiumAccount(
//     "Lakshya",
//     "lakshya@gmail.com",
//     "Gold"
// );

// console.log(obj.username);
// console.log(obj.email);
// console.log(obj.subscriptionPlan);


