// Resumen en texto plano para asistentes de IA (formato llms.txt).
import S from '../datos/sitio.json';
import SV from '../datos/servicios.json';
const N = S.negocio, U = S.config.url;
const t = [
  `# ${N.nombre_largo}`,
  '',
  `> Notaría pública en ${N.direccion.ciudad}, ${N.direccion.estado}, México. ${N.cargo}: ${N.notario}. Escrituras de compraventa y donación de inmuebles, adjudicación por herencia, testamentos, poderes notariales, cartas permiso para menores y constancias. Los costos se cotizan por WhatsApp; el sitio no publica precios.`,
  '',
  '## Datos de contacto',
  `- Dirección: ${N.direccion.calle}, ${N.direccion.colonia}, C.P. ${N.direccion.cp}, ${N.direccion.ciudad}, ${N.direccion.estado_abrev}`,
  `- Cómo llegar: ${N.referencias} ${N.estacionamiento}`,
  `- WhatsApp: ${N.telefonos.whatsapp} (https://wa.me/${N.telefonos.whatsapp_e164.replace(/\D/g, '')})`,
  `- Teléfono: ${N.telefonos.fijo}`,
  `- Correo: ${N.correo}`,
  `- Horario: ${N.horario.map((h) => `${h.dias}: ${h.texto}`).join('; ')}. ${N.horario_nota}`,
  `- Zona que atiende: ${N.areas_atendidas.join(', ')} y la región`,
  `- Formas de pago: ${N.formas_pago.join(', ')}`,
  `- Mapa: ${N.url_como_llegar}`,
  '',
  '## Trámites principales (requisitos, pasos y preguntas frecuentes)',
  ...SV.principales.map((s) => `- [${s.nombre}](${U}/servicios/${s.slug}/): ${s.corto}`),
  '',
  '## Otros servicios',
  ...SV.otros.flatMap((g) => g.items.filter((i) => !i.slug).map((i) => `- ${i.nombre} (${g.grupo}): ${i.texto}`)),
  '',
  '## Páginas',
  `- [Inicio](${U}/): la notaría, qué hace un notario, cómo prepararse para la cita, ubicación y preguntas generales`,
  `- [Servicios](${U}/servicios/): catálogo completo`,
  `- [Contacto](${U}/contacto/): WhatsApp, teléfono, correo, horario, mapa y formulario`,
  `- [Aviso de privacidad](${U}/aviso-de-privacidad/)`,
  '',
];
export const GET = () => new Response(t.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
