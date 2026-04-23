import { motion, useInView } from "framer-motion";
import { useNavigate } from "react-router-dom";
import { useRef, useState } from "react";
import Tilt from "react-parallax-tilt";

function LandingPage() {

const navigate = useNavigate();
const [pos, setPos] = useState({x:0, y:0});

// cursor glow
const handleMouseMove = (e)=>{
  setPos({x:e.clientX, y:e.clientY});
};

// scroll animation hook
const Section = ({children})=>{
  const ref = useRef(null);
  const isInView = useInView(ref, {once:true});

  return(
    <motion.div
      ref={ref}
      initial={{opacity:0, y:80}}
      animate={isInView ? {opacity:1, y:0} : {}}
      transition={{duration:0.8}}
    >
      {children}
    </motion.div>
  )
};

return (

<div
onMouseMove={handleMouseMove}
className="bg-black text-white min-h-screen overflow-hidden"
>

{/* CURSOR GLOW */}
<div
className="fixed w-40 h-40 bg-blue-500 opacity-20 blur-3xl rounded-full pointer-events-none"
style={{
  left: pos.x - 80,
  top: pos.y - 80
}}
/>

{/* PARTICLES */}
<div className="absolute inset-0 z-0">
{[...Array(40)].map((_,i)=>(
  <motion.div
    key={i}
    className="absolute w-1 h-1 bg-white rounded-full"
    animate={{
      y:[0,-100,0],
      opacity:[0,1,0]
    }}
    transition={{
      duration:5,
      repeat:Infinity,
      delay:i*0.2
    }}
    style={{
      left: `${Math.random()*100}%`,
      top: `${Math.random()*100}%`
    }}
  />
))}
</div>

{/* NAVBAR */}
<nav className="flex justify-between items-center px-10 py-6 relative z-10">
<h1 className="text-2xl font-bold text-blue-400">
AS Portfolio Builder
</h1>

<motion.button
whileHover={{scale:1.1}}
whileTap={{scale:0.95}}
onClick={()=>navigate("/profile")}
className="px-6 py-2 rounded-lg border border-blue-500 hover:bg-blue-500 hover:text-black transition"
>
Get Started
</motion.button>
</nav>

{/* HERO */}
<section className="flex flex-col items-center text-center mt-32 px-6 relative z-10">

<motion.h1
initial={{opacity:0,y:-40}}
animate={{opacity:1,y:0}}
transition={{duration:1}}
className="text-6xl font-bold"
>
Build Portfolio <br/>
<span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-500">
Using AI
</span>
</motion.h1>

<motion.p
initial={{opacity:0}}
animate={{opacity:1}}
transition={{delay:0.5}}
className="mt-6 text-gray-400 max-w-xl"
>
Create modern portfolios instantly with AI-powered templates and animations.
</motion.p>

<motion.button
whileHover={{scale:1.1}}
whileTap={{scale:0.9}}
onClick={()=>navigate("/profile")}
className="mt-10 px-10 py-4 rounded-xl bg-gradient-to-r from-blue-500 to-purple-600"
>
Create Portfolio
</motion.button>

</section>

<section className="mt-40 px-10 relative z-10">

<div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-10">

{["AI Powered","Multiple Templates","Modern UI"].map((item,i)=>(

<Tilt
key={i}
tiltMaxAngleX={15}
tiltMaxAngleY={15}
perspective={1000}
transitionSpeed={1000}
scale={1.05}
glareEnable={true}
glareMaxOpacity={0.3}
className="rounded-2xl"
>

<div className="bg-gray-900 p-8 rounded-2xl shadow-lg border border-gray-800 hover:shadow-blue-500/40 transition duration-300">

<h3 className="text-xl font-bold mb-3 text-white">
{item}
</h3>

<p className="text-gray-400">
Experience next-gen portfolio building with smooth UI and interactive effects.
</p>

</div>

</Tilt>

))}

</div>

</section>

{/* CTA */}
<Section>
<section className="mt-40 text-center relative z-10">

<h2 className="text-4xl font-bold mb-6">
Start Building Today
</h2>



</section>
</Section>

{/* FOOTER */}
<footer className="mt-32 text-center text-gray-500 pb-10 relative z-10">
© 2026 Smart Portfolio Builder
</footer>

</div>

);

}

export default LandingPage;