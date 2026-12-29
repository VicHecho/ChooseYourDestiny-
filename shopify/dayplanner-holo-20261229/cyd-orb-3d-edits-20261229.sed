s@var orb=document\.getElementById('dpOrb');if(!orb)return;@var orb=document.getElementById('dpOrb');if(!orb)return; var holo=!!orb.closest('[data-orb="holo"]');@
s@sc\.add(new THREE\.HemisphereLight(0xcfe8ff,0x020418,\.6));@sc.add(holo?new THREE.HemisphereLight(0xffffff,0xd9d3ff,1.1):new THREE.HemisphereLight(0xcfe8ff,0x020418,.6));@
s@var rim=new THREE\.DirectionalLight(0x3b6bff,4);@var rim=new THREE.DirectionalLight(holo?0xffb3e6:0x3b6bff,holo?2.5:4);@
s@var rim2=new THREE\.DirectionalLight(0x9fd4ff,2);@var rim2=new THREE.DirectionalLight(holo?0x9ff0ff:0x9fd4ff,2);@
s@gr\.addColorStop(0,'#cfe8ff');gr\.addColorStop(\.35,'#1238ff');gr\.addColorStop(\.6,'#030a3a');gr\.addColorStop(1,'#000');@if(holo){gr.addColorStop(0,'#ffffff');gr.addColorStop(.3,'#ffd6f1');gr.addColorStop(.55,'#bff3ff');gr.addColorStop(.8,'#d9d3ff');gr.addColorStop(1,'#8f88b8')}else{gr.addColorStop(0,'#cfe8ff');gr.addColorStop(.35,'#1238ff');gr.addColorStop(.6,'#030a3a');gr.addColorStop(1,'#000')}@
s@new THREE\.MeshPhysicalMaterial({color:0x040a2e,roughness:\.12,metalness:\.1,clearcoat:1,clearcoatRoughness:\.05,envMapIntensity:1\.1,side:THREE\.DoubleSide})@new THREE.MeshPhysicalMaterial(holo?{color:0xf4f2ff,roughness:.16,metalness:.85,clearcoat:1,clearcoatRoughness:.06,iridescence:1,iridescenceIOR:1.5,iridescenceThicknessRange:[200,700],envMapIntensity:1.25,side:THREE.DoubleSide}:{color:0x040a2e,roughness:.12,metalness:.1,clearcoat:1,clearcoatRoughness:.05,envMapIntensity:1.1,side:THREE.DoubleSide})@
s@color:0x020730,roughness:1,side:THREE\.BackSide,emissive:0x030a3a,@color:holo?0x1b1740:0x020730,roughness:1,side:THREE.BackSide,emissive:holo?0x2a2160:0x030a3a,@
s@new THREE\.MeshStandardMaterial({color:0x9fd4ff,emissive:0x1238ff,@new THREE.MeshStandardMaterial({color:holo?0xffffff:0x9fd4ff,emissive:holo?0x7a6cff:0x1238ff,@
s@new THREE\.MeshStandardMaterial({color:0x2a5bff,emissive:0x0a1a8a,@new THREE.MeshStandardMaterial({color:holo?0xcfc6ff:0x2a5bff,emissive:holo?0x4d40c0:0x0a1a8a,@
s@tg\.fillStyle='#9fd4ff';tg\.fill();tg\.lineWidth=10;tg\.strokeStyle='#e8f2ff';@tg.fillStyle=holo?'#ffffff':'#9fd4ff';tg.fill();tg.lineWidth=10;tg.strokeStyle=holo?'#b7a3ff':'#e8f2ff';@
s@tg\.fillStyle='#030a3a';tg\.textAlign='center';@tg.fillStyle=holo?'#24213f':'#030a3a';tg.textAlign='center';@
s@tg\.font=fs+'px "Special Elite","Courier New",monospace';@tg.font=holo?('600 '+fs+'px Outfit,sans-serif'):(fs+'px "Special Elite","Courier New",monospace');@
s@new THREE\.PointsMaterial({color:0x9fd4ff,size:\.05,transparent:true,opacity:0,depthWrite:false,blending:THREE\.AdditiveBlending})@new THREE.PointsMaterial({color:holo?0x7a6cff:0x9fd4ff,size:holo?.06:.05,transparent:true,opacity:0,depthWrite:false,blending:holo?THREE.NormalBlending:THREE.AdditiveBlending})@
s@new THREE\.MeshBasicMaterial({color:0x1238ff,transparent:true,opacity:\.4,depthWrite:false})@new THREE.MeshBasicMaterial({color:holo?0x9d8cff:0x1238ff,transparent:true,opacity:holo?.22:.4,depthWrite:false})@
s@halo\.material\.opacity=\.4+@halo.material.opacity=(holo?.22:.4)+@
s@blue=new THREE\.Color(0x9fd4ff)@blue=new THREE.Color(holo?0xffffff:0x9fd4ff)@
s@eBlue=new THREE\.Color(0x1238ff)@eBlue=new THREE.Color(holo?0x7a6cff:0x1238ff)@
