console.log("SCRIPT JS IS WORKING!");
async function getRecommendations() {
    console.log("BUTTON FUNCTION IS WORKING!");

    const loading = document.getElementById("loading");
    const results = document.getElementById("results");
    const container =
        document.getElementById("recommendation-container");

    // Get selected skills
    const skillElements =
        document.querySelectorAll(".skill:checked");

    const skills =
        Array.from(skillElements).map(
            item => item.value
        );


    // Get selected interests
    const interestElements =
        document.querySelectorAll(".interest:checked");

    const interests =
        Array.from(interestElements).map(
            item => item.value
        );


    // Get goal
    const goal =
        document.getElementById("goal").value;


    // Validation
    if (
        skills.length === 0 &&
        interests.length === 0
    ) {

        alert(
            "Please select at least one skill or interest."
        );

        return;
    }


    // Show loading
    loading.style.display = "block";

    results.style.display = "none";


    try {
        console.log("SENDING DATA TO FLASK...");
        const response = await fetch(
            "/recommend",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    skills: skills,
                    interests: interests,
                    goal: goal
                })
            }
        );


        const data = await response.json();
        console.log("FLASK RESPONSE:", data);
console.log(
    "RECOMMENDATIONS JSON:",
    JSON.stringify(data.recommendations, null, 2)
);


        container.innerHTML = "";


        data.recommendations.forEach(
            (career, index) => {

                const card =
                    document.createElement("div");

                card.className =
                    "career-card";


                const skillsHTML =
                    career.skills
                    .map(
                        skill =>
                            `<li>${skill}</li>`
                    )
                    .join("");


                const coursesHTML =
                    career.courses
                    .map(
                        course =>
                            `<li>${course}</li>`
                    )
                    .join("");


                const resourcesHTML =
                    career.resources
                    .map(
                        resource =>
                            `<li>${resource}</li>`
                    )
                    .join("");


                card.innerHTML = `

                    <h3>
                        ${index + 1}.
                        ${career.career}
                    </h3>

                    <div class="score">
                        ${career.score}% Match
                    </div>

                    <h4>Required Skills</h4>

                    <ul>
                        ${skillsHTML}
                    </ul>


                    <h4>Recommended Courses</h4>

                    <ul>
                        ${coursesHTML}
                    </ul>


                    <h4>Learning Resources</h4>

                    <ul>
                        ${resourcesHTML}
                    </ul>

                `;


                container.appendChild(card);

            }
        );


        // Hide loading
        loading.style.display = "none";

        // Show results
        results.style.display = "block";


        // Scroll to results
        results.scrollIntoView({
            behavior: "smooth"
        });


    } catch (error) {

        loading.style.display = "none";

        alert(
            "Something went wrong. Please make sure Flask is running."
        );

        console.error(error);
    }

}