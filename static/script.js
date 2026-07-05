const form = document.getElementById("resumeForm");
const loading = document.getElementById("loading");
const output = document.getElementById("output");

form.addEventListener("submit", async function(e){

    e.preventDefault();

    loading.style.display="block";
    output.innerHTML="";

    const data=new FormData();

    data.append("file",document.getElementById("file").files[0]);
    data.append("company",document.getElementById("company").value);
    data.append("job_description",document.getElementById("jd").value);

    try{

        const response=await fetch("/analyze",{

            method:"POST",
            body:data

        });

        const result=await response.json();

        loading.style.display="none";

        output.innerHTML=`

        <div class="card">
            <h2>ATS Score</h2>
            <h1>${result.ats_score}</h1>
        </div>

        <div class="card">
            <h2>Placement Risk</h2>
            <p>${result.placement_risk}</p>
        </div>

        <div class="card">
            <h2>Resume Summary</h2>
            <p>${result.resume_summary}</p>
        </div>

        <div class="card">
            <h2>Strengths</h2>
            <ul>
            ${result.strengths.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>Weaknesses</h2>
            <ul>
            ${result.weaknesses.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>Missing Skills</h2>
            <ul>
            ${result.missing_skills.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>Technical Questions</h2>
            <ul>
            ${result.technical_questions.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>HR Questions</h2>
            <ul>
            ${result.hr_questions.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>30-Day Roadmap</h2>
            <ul>
            ${result.roadmap.map(i=>`<li>${i}</li>`).join("")}
            </ul>
        </div>

        <div class="card">
            <h2>LinkedIn Summary</h2>
            <p>${result.linkedin_summary}</p>
        </div>

        `;

    }

    catch(err){

        loading.style.display="none";

        output.innerHTML=`
        <div class="card">
        <h2>Error</h2>
        <p>${err}</p>
        </div>
        `;

    }

});