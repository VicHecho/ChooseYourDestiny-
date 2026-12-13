const GTarget = () => <GStill name="Target" img="house" move="in" n={1} ghost="objective meaning" dir={1}>Pick something still: a building, a table, a tree.</GStill>;
const GDecode = () => <GStill name="Decode" img="tree" move="up" n={2} ghost="semantic decoder" dir={-1}>Decode what it means to you, in your own story.</GStill>;
const GPeople = () => <GStill name="People" img="crowd" move="out" n={3} ghost="path of presence" dir={1}>Go where people are. Go where things happen.</GStill>;
const GFriction = () => <GStill name="Friction" img="wall" move="left" n={4} ghost="transmute resistance" dir={-1}>Work where there's resistance. Friction is a catalyst.</GStill>;
const GLight = () => <GStill name="Light" img="rays" move="right" n={5} ghost="eternal victory" dir={1}>Under a higher purpose, the resistance falls.</GStill>;
