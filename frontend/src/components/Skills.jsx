function Skills({ data }){

const skills = data.skills.split(",");

return(

<section id="skills" className="py-16 px-10">

<h2 className="text-3xl font-bold mb-8 text-center">
Tech Stack
</h2>

<div className="grid grid-cols-2 md:grid-cols-4 gap-6">

{skills.map((skill,index)=>(
<div
key={index}
className="bg-white shadow rounded p-4 text-center"
>
{skill}
</div>
))}

</div>

</section>

);

}

export default Skills;