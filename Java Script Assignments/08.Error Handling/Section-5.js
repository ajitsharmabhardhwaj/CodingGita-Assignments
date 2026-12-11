// Question-1
// function test() {
//   try {
//     return "From try";
//   } finally {
//     console.log("Finally runs");
//   }
// }
// console.log(test());

// Question-2
// function test(){
//     try{
//         return "Hello"
//     }finally{
//         console.log("Cleanup done")
//     }
// }
// console.log(test())

// // 1. run finally
// // 2. return

// Question-3
// try {
//     try {
//         console.log("Inside try");
//         throw new Error("Something went wrong");
//     } catch (error) {
//         console.log("Inside catch");
//         throw error; // Re-throw the error
//     } finally {
//         console.log("Inside finally");
//     }
// } catch (error) {
//     console.log("Outer catch:", error.message);
// }
