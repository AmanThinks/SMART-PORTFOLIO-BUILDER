function Experience({ data }){

return(

<section className="py-16 px-10">

<h2 className="text-3xl font-bold text-center mb-8">
Experience
</h2>

<div className="max-w-3xl mx-auto">

<h3 className="text-xl font-bold">
{data.experience_role}
</h3>

<p>{data.experience_company}</p>

<p className="mt-2">{data.experience_tasks}</p>

<p className="mt-2">
Tools: {data.experience_tools}
</p>

</div>

</section>

);

}

export default Experience;