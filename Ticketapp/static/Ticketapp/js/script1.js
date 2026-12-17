// console.log("js connected");
// console.log("sukeshni");

// let images =[
//     "/static/Ticketapp/images/eetha.jpg",
//     "/static/Ticketapp/images/ramayana-.jpg",
//     "/static/Ticketapp/images/gunmaster.jpg",
//     "/static/Ticketapp/images/Yeh-Prem-Mol-Liya.webp"
// ];
// let current = 0;
// const dots =document.querySelectorAll("#bannerDots span");
// function changePoster(){
//     document.getElementById("poster").src = images[current];
//     dots.forEach(dot => {
//         dot.classList.remove("active");
//     });
//     dots[current].classList.add("active");
// }
// setInterval(function(){
//     current++;
//     if (current >= images.length){
//         current=0;
//     }
//     changePoster()
// },3000);

console.log("sukeshniiii hiiiii")
document.addEventListener("DOMContentLoaded", function () {

    const track = document.getElementById("bannerTrack");
    const slides = document.querySelectorAll(".banner-slide");
    const dots = document.querySelectorAll("#bannerDots span");

    let currentIndex = 0;

    function changeSlide(index) {

        currentIndex = index;

        track.style.transform = `translateX(-${index * 100}%)`;

        dots.forEach((dot, i) => {
            dot.classList.toggle("active", i === index);
        });
    }

    // Automatic slider
    setInterval(function () {

        currentIndex = (currentIndex + 1) % slides.length;

        changeSlide(currentIndex);

    }, 3000);

    // Manual dot navigation
    dots.forEach((dot, index) => {

        dot.addEventListener("click", function () {
            changeSlide(index);
        });

    });

});

