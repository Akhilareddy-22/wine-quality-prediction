function predictWine() {

    let alcohol = Number(document.getElementById("alc").value);

    let quality = 5;

    if(alcohol >= 12){
        quality = 8;
    }
    else if(alcohol >= 10){
        quality = 6;
    }

    document.getElementById("quality").innerHTML =
        "Quality: " + quality;

    let category = "";

    if(quality <= 4){
        category = "Poor Quality Wine";
    }
    else if(quality <= 6){
        category = "Good/Average Quality Wine";
    }
    else{
        category = "Excellent Quality Wine";
    }

    document.getElementById("category").innerHTML =
        "Category: " + category;

    const ctx = document.getElementById("wineChart");

    new Chart(ctx,{
        type:'bar',
        data:{
            labels:[
                'Alcohol',
                'Quality'
            ],
            datasets:[{
                label:'Wine Analysis',
                data:[alcohol, quality]
            }]
        }
    });
}