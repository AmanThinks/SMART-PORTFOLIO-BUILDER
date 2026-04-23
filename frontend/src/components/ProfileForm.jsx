import { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import { motion, AnimatePresence } from "framer-motion";

function ProfileForm() {

const navigate = useNavigate();
const [step, setStep] = useState(1);
const [loading,setLoading] = useState(false);
const [error,setError] = useState("");

const [formData,setFormData] = useState({
full_name:"",
target_role:"",
email:"",
linkedin_url:"",
github_url:"",
location:"",
skills:"",
experience_level:"",
experience_role:"",
experience_company:"",
experience_tasks:"",
experience_tools:"",
project_name:"",
project_problem:"",
project_tech:"",
project_features:"",
degree:"",
college_name:"",
passout_year:"",
cert_name:"",
cert_issuer:"",
cert_year:"",
template:""
});

const requiredFields = {
full_name:"Full name",
target_role:"Target role",
email:"Email",
linkedin_url:"LinkedIn URL",
skills:"Skills",
experience_level:"Experience level",
experience_role:"Experience role",
experience_company:"Experience company",
experience_tasks:"Experience tasks",
experience_tools:"Experience tools",
project_name:"Project name",
project_problem:"Project problem",
project_tech:"Project tech stack",
project_features:"Project features",
degree:"Degree",
college_name:"College name",
passout_year:"Passout year",
template:"Template"
};

const fieldSteps = {
full_name:1,
target_role:1,
email:1,
linkedin_url:1,
skills:2,
experience_level:2,
experience_role:3,
experience_company:3,
experience_tasks:3,
experience_tools:3,
project_name:4,
project_problem:4,
project_tech:4,
project_features:4,
degree:5,
college_name:5,
passout_year:5,
template:6
};

const handleChange=(e)=>{
setFormData({...formData,[e.target.name]:e.target.value});
setError("");
};

const nextStep=()=>setStep(step+1);
const prevStep=()=>setStep(step-1);

const handleSubmit=async(e)=>{
e.preventDefault();

const missingFields = Object.keys(requiredFields).filter(
key=>!formData[key] || formData[key].trim() === ""
);

if(missingFields.length > 0){
const firstMissingField = missingFields[0];
setStep(fieldSteps[firstMissingField]);
setError(`Please fill: ${missingFields.map(key=>requiredFields[key]).join(", ")}`);
return;
}

setLoading(true);

const form = new FormData();
Object.keys(formData).forEach(key=>{
if(formData[key] !== ""){
form.append(key,formData[key]);
}
});

try{
const res = await axios.post(
"http://127.0.0.1:8000/profile/generate-portfolio",
form
);

navigate("/portfolio",{
state:{
previewHtml:res.data.preview_html,
downloadUrl:res.data.download_url,
fileName:res.data.file_name,
templateUsed:res.data.template_used,
validation:res.data.validation
}
});

}catch(err){
console.error(err.response?.data || err);
alert("Failed to generate portfolio");
}

setLoading(false);
};

const steps = ["Basic","Skills","Experience","Project","Education","Template"];

return(

<div className="min-h-screen flex items-center justify-center bg-black px-4 relative overflow-hidden">

{/* GLOW BACKGROUND */}
<div className="absolute w-[400px] h-[400px] bg-blue-500 blur-3xl opacity-20 top-[-100px] left-[-100px]" />
<div className="absolute w-[400px] h-[400px] bg-purple-500 blur-3xl opacity-20 bottom-[-100px] right-[-100px]" />

<div className="relative z-10 w-full max-w-3xl">

<h2 className="text-3xl text-white text-center mb-6 font-bold">
Create Portfolio
</h2>

{/* PROGRESS BAR */}
<div className="flex justify-between mb-6 text-xs text-gray-400">
{steps.map((s,i)=>(
<span key={i} className={step === i+1 ? "text-blue-400" : ""}>
{s}
</span>
))}
</div>

<div className="w-full bg-gray-800 h-2 rounded-full mb-8">
<div
className="bg-blue-500 h-2 rounded-full transition-all duration-500"
style={{width:`${(step/6)*100}%`}}
></div>
</div>

<form
onSubmit={handleSubmit}
className="backdrop-blur-xl bg-white/10 border border-white/20 rounded-2xl p-6"
>

{error && (
<div className="mb-4 rounded-md border border-red-400 bg-red-500/10 p-3 text-sm text-red-200">
{error}
</div>
)}

<AnimatePresence mode="wait">

{/* STEP 1 */}
{step === 1 && (
<motion.div key="1" initial={{x:100,opacity:0}} animate={{x:0,opacity:1}} exit={{x:-100,opacity:0}}>
<input name="full_name" placeholder="Full Name *" value={formData.full_name} onChange={handleChange} required className="input mb-3"/>
<input name="target_role" placeholder="Target Role *" value={formData.target_role} onChange={handleChange} required className="input mb-3"/>
<input name="email" type="email" placeholder="Email *" value={formData.email} onChange={handleChange} required className="input mb-3"/>
<input name="linkedin_url" placeholder="LinkedIn URL *" value={formData.linkedin_url} onChange={handleChange} required className="input mb-3"/>
<input name="github_url" placeholder="GitHub URL" value={formData.github_url} onChange={handleChange} className="input mb-3"/>
<input name="location" placeholder="Location" value={formData.location} onChange={handleChange} className="input"/>
</motion.div>
)}

{/* STEP 2 */}
{step === 2 && (
<motion.div key="2" initial={{x:100,opacity:0}} animate={{x:0,opacity:1}} exit={{x:-100,opacity:0}}>
<textarea name="skills" placeholder="Skills *" value={formData.skills} onChange={handleChange} required className="input mb-3" rows="4"/>
<input name="experience_level" placeholder="Experience Level *" value={formData.experience_level} onChange={handleChange} required className="input"/>
</motion.div>
)}

{/* STEP 3 */}
{step === 3 && (
<motion.div key="3">
<input name="experience_role" placeholder="Role *" value={formData.experience_role} onChange={handleChange} required className="input mb-3"/>
<input name="experience_company" placeholder="Company *" value={formData.experience_company} onChange={handleChange} required className="input mb-3"/>
<textarea name="experience_tasks" placeholder="Experience Tasks *" value={formData.experience_tasks} onChange={handleChange} required className="input mb-3" rows="4"/>
<input name="experience_tools" placeholder="Experience Tools *" value={formData.experience_tools} onChange={handleChange} required className="input"/>
</motion.div>
)}

{/* STEP 4 */}
{step === 4 && (
<motion.div key="4">
<input name="project_name" placeholder="Project Name *" value={formData.project_name} onChange={handleChange} required className="input mb-3"/>
<textarea name="project_problem" placeholder="Project Problem *" value={formData.project_problem} onChange={handleChange} required className="input mb-3" rows="4"/>
<input name="project_tech" placeholder="Tech Stack *" value={formData.project_tech} onChange={handleChange} required className="input mb-3"/>
<textarea name="project_features" placeholder="Project Features *" value={formData.project_features} onChange={handleChange} required className="input" rows="4"/>
</motion.div>
)}

{/* STEP 5 */}
{step === 5 && (
<motion.div key="5">
<input name="degree" placeholder="Degree *" value={formData.degree} onChange={handleChange} required className="input mb-3"/>
<input name="college_name" placeholder="College Name *" value={formData.college_name} onChange={handleChange} required className="input mb-3"/>
<input name="passout_year" placeholder="Passout Year *" value={formData.passout_year} onChange={handleChange} required className="input mb-3"/>
<input name="cert_name" placeholder="Certification Name" value={formData.cert_name} onChange={handleChange} className="input mb-3"/>
<input name="cert_issuer" placeholder="Certification Issuer" value={formData.cert_issuer} onChange={handleChange} className="input mb-3"/>
<input name="cert_year" placeholder="Certification Year" value={formData.cert_year} onChange={handleChange} className="input"/>
</motion.div>
)}

{/* STEP 6 */}
{step === 6 && (
<motion.div key="6">
<select name="template" value={formData.template} onChange={handleChange} required className="input">
<option value="">Select Template</option>
<option value="devcraft">DevCraft</option>
<option value="cybershield">CyberShield</option>
<option value="datainsight">DataInsight</option>
</select>
</motion.div>
)}

</AnimatePresence>

{/* BUTTONS */}
<div className="flex justify-between mt-6">

{step > 1 && (
<button type="button" onClick={prevStep} className="btn">
Back
</button>
)}

{step < 6 ? (
<button type="button" onClick={nextStep} className="btn">
Next
</button>
) : (
<button type="submit" className="btn">
{loading ? "Loading preview..." : "Preview Portfolio"}
</button>
)}

</div>

</form>

</div>

</div>

);
}

export default ProfileForm;
