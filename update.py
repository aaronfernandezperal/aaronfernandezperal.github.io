from pathlib import Path
p=Path('/mnt/data/portfolio_work/index.html')
s=p.read_text(encoding='utf-8')
# Lead: clearer role focus
s=s.replace('Técnico de Sistemas Microinformáticos y Redes, y estudiante de ASIR. Me gusta entender cómo funcionan los equipos y las redes por dentro, y resolver lo que falla.', 'Técnico de Sistemas Microinformáticos y Redes y estudiante de 1.º de ASIR. Tengo experiencia en soporte técnico, despliegue de equipos y resolución de incidencias de hardware, software y red.')
# Nav puts practical experience first
s=s.replace('<ul><li><a href="#proyectos">Proyectos</a></li><li><a href="#practicas">Prácticas</a></li><li><a href="#formacion">Formación</a></li><li><a href="#contacto">Contacto</a></li></ul>', '<ul><li><a href="#practicas">Experiencia</a></li><li><a href="#proyectos">Proyectos</a></li><li><a href="#competencias">Competencias</a></li><li><a href="#formacion">Formación</a></li><li><a href="#contacto">Contacto</a></li></ul>')
# CTA linkedin in hero
s=s.replace('<a class="btn" href="#proyectos">Ver proyectos</a>\n<a class="btn" href="https://mail.google.com/', '<a class="btn" href="#proyectos">Ver proyectos</a>\n<a class="btn" href="https://www.linkedin.com/in/aaron-fernandez-peral" target="_blank" rel="noopener">LinkedIn</a>\n<a class="btn" href="https://mail.google.com/')
# Improve stats copy
s=s.replace('<div><b>EducaMadrid</b>Prácticas de soporte técnico</div>', '<div><b>NetCheck</b>Prácticas de soporte técnico</div>')
# Move practices before projects so professional experience is immediately visible
start=s.index('<section id="practicas">')
end=s.index('\n<section id="formacion">', start)
pract=s[start:end]
s=s[:start]+s[end:]
insert=s.index('<section id="proyectos">')
s=s[:insert]+pract+'\n\n'+s[insert:]
# Rename section title and add a compact evidence intro
s=s.replace('<section id="practicas">\n<h2>Prácticas</h2>', '<section id="practicas">\n<h2>Experiencia práctica</h2>')
# Add skills section before education
marker='<section id="formacion">'
skills='''<section id="competencias">\n<h2>Competencias técnicas</h2>\n<div class="grid2">\n<div class="card rv"><h3>Sistemas y virtualización</h3><ul><li>Windows y Linux: instalación y configuración básica.</li><li>BIOS/UEFI, particionado MBR/GPT y clonación con Clonezilla.</li><li>Máquinas virtuales con VirtualBox, si procede según la práctica realizada.</li></ul></div>\n<div class="card rv"><h3>Redes y administración</h3><ul><li>Redes LAN, direccionamiento IP, routers y switches.</li><li>DHCP, DNS y Active Directory: gestión básica.</li><li>RIPv2, ACL, SSH y SCP.</li></ul></div>\n<div class="card rv"><h3>Soporte técnico</h3><ul><li>Montaje y mantenimiento de equipos.</li><li>Diagnóstico y resolución de incidencias de hardware, software y red.</li><li>AnyDesk y Escritorio Remoto.</li></ul></div>\n<div class="card rv"><h3>Herramientas</h3><ul><li>Cisco Packet Tracer, Clonezilla, GParted.</li><li>Migasfree y Epoptes.</li><li>Microsoft Word, Excel, PowerPoint y Outlook.</li></ul></div>\n</div>\n</section>\n\n'''
# Avoid claiming VirtualBox if no evidence in this exact portfolio: label as only if true would be awkward; remove it
skills=skills.replace('<li>Máquinas virtuales con VirtualBox, si procede según la práctica realizada.</li>','')
s=s.replace(marker,skills+marker)
# Improve practice case title and guide text
s=s.replace('<div class="card rv"><h3>Prácticas de soporte técnico (FCT) · NetCheck</h3>', '<div class="card rv"><h3>Despliegue y soporte de equipos · NetCheck</h3>')
s=s.replace('Documenté paso a paso la instalación con tablas de particiones MBR y GPT: BIOS, Secure Boot, arranque desde USB, GParted y terminal.', 'Documenté el proceso de instalación y preparación de equipos: BIOS/UEFI, Secure Boot, arranque desde USB, particionado MBR/GPT y uso de GParted.')
p.write_text(s,encoding='utf-8')
