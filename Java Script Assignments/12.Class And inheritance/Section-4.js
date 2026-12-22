// Question-1
// class MediaPlayer {
//     play() {
//         console.log("Playing media...");
//     }
// }
// class VideoPlayer extends MediaPlayer {
//     play() {
//         console.log("Playing video with subtitles");
//     }
// }
// const v = new VideoPlayer();
// v.play(); // Playing video with subtitles

// Question-2
// class NotificationService {
//     send() {
//         console.log("Sending notification");
//     }
// }
// class PushNotification extends NotificationService {
//     send() {
//         super.send();
//         console.log("Push notification delivered");
//     }
// }
// const n = new PushNotification();
// n.send();// Push notification delivered

// Question-4
// class Transport{
//     move(){
//         console.log("Transport is moving")
//     }
// }
// class Train extends Transport{
//     move(){
//         console.log("Train is moving")
//     }
// }
// class Airoplane extends Transport{
//     move(){
//         console.log("Airoplane is moving")
//     }
// }

// let t = new Train()
// let a = new Airoplane()
// t.move()
// a.move()

// Question-5
// class Report{
//     generate(){
//         console.log("Report is Generated")
//     }
// }

// class PDFReport extends Report{
//     // super.generate()
//     generate(){
//         super.generate()
//         console.log("generate by PDF")
//     }
// }

// class ExcelReport extends Report{
//     generate(){
//         super.generate()
//         console.log("generate by Excel")
//     }
// }

// let p = new PDFReport()
// let e = new ExcelReport()
// p.generate()
// e.generate()