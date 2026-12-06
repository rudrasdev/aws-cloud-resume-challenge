
const API_URL = "https://f5s6929gx0.execute-api.ap-south-1.amazonaws.com/prod/count";

async function getVisitorCount() {

    try {

        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("API request failed");
        }

        const data = await response.json();

        document.getElementById("visitor-count").innerText =
            data.count;

    } catch (error) {

        console.log(error);

        document.getElementById("visitor-count").innerText =
            "Unable to load";
    }
}

getVisitorCount();
