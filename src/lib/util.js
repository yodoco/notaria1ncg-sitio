// Utilidades compartidas: enlaces de WhatsApp, teléfono y datos estructurados (schema.org).
import S from '../datos/sitio.json';
import SV from '../datos/servicios.json';

export const N = S.negocio;
export const URL_SITIO = S.config.url;
export const principales = SV.principales;
export const porSlug = Object.fromEntries(SV.principales.map((s) => [s.slug, s]));

const numeroWA = N.telefonos.whatsapp_e164.replace(/\D/g, '');
export const wa = (texto = S.whatsapp.general) => `https://wa.me/${numeroWA}?text=${encodeURIComponent(texto)}`;
export const waServicio = (nombre) => wa(S.whatsapp.servicio.replace('{servicio}', nombre.toLowerCase()));
export const waConsulta = (nombre) => wa(S.whatsapp.consulta.replace('{servicio}', nombre.toLowerCase()));
export const tel = `tel:${N.telefonos.fijo_e164}`;
export const correo = `mailto:${N.correo}`;
export const abs = (ruta) => new URL(ruta, URL_SITIO).href;
export const rutaServicio = (slug) => `/servicios/${slug}/`;
export const direccionTexto = `${N.direccion.calle}, ${N.direccion.colonia}, C.P. ${N.direccion.cp}, ${N.direccion.ciudad}, ${N.direccion.estado_abrev}`;

// Datos estructurados
export const ID_NOTARIA = `${URL_SITIO}/#notaria`;
export const ID_SITIO = `${URL_SITIO}/#sitio`;

export function schemaNotaria() {
  return {
    '@context': 'https://schema.org',
    '@type': 'Notary',
    '@id': ID_NOTARIA,
    name: N.nombre_largo,
    alternateName: [N.nombre, N.nombre_google, 'Notaría 1 Nuevo Casas Grandes'],
    description: `Notaría Pública No. 1 del Distrito Judicial Galeana, en Nuevo Casas Grandes, Chihuahua. Titular: ${N.notario}.`,
    url: `${URL_SITIO}/`,
    logo: abs('/logo-notaria1.png'),
    image: [abs('/fotos/fachada.webp'), abs('/fotos/recepcion.webp'), abs('/og-image.png')],
    telephone: N.telefonos.fijo_e164,
    email: N.correo,
    address: {
      '@type': 'PostalAddress',
      streetAddress: `${N.direccion.calle}, ${N.direccion.colonia}`,
      addressLocality: N.direccion.ciudad,
      addressRegion: N.direccion.estado,
      postalCode: N.direccion.cp,
      addressCountry: N.direccion.pais,
    },
    geo: { '@type': 'GeoCoordinates', latitude: N.geo.lat, longitude: N.geo.lng },
    hasMap: N.url_como_llegar,
    openingHoursSpecification: N.horario_schema.map((h) => ({
      '@type': 'OpeningHoursSpecification', dayOfWeek: h.dias, opens: h.abre, closes: h.cierra,
    })),
    areaServed: N.areas_atendidas.map((c) => ({ '@type': 'City', name: `${c}, Chihuahua` })),
    paymentAccepted: N.formas_pago.join(', '),
    currenciesAccepted: 'MXN',
    contactPoint: [
      { '@type': 'ContactPoint', contactType: 'customer service', telephone: N.telefonos.whatsapp_e164, availableLanguage: 'es', contactOption: 'WhatsApp' },
      { '@type': 'ContactPoint', contactType: 'customer service', telephone: N.telefonos.fijo_e164, email: N.correo, availableLanguage: 'es' },
    ],
    hasOfferCatalog: {
      '@type': 'OfferCatalog',
      name: 'Servicios notariales',
      itemListElement: SV.principales.map((s) => ({
        '@type': 'Offer',
        itemOffered: { '@type': 'Service', name: s.nombre, url: abs(rutaServicio(s.slug)) },
      })),
    },
  };
}

export function schemaSitio() {
  return {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    '@id': ID_SITIO,
    url: `${URL_SITIO}/`,
    name: N.nombre_largo,
    inLanguage: 'es-MX',
    publisher: { '@id': ID_NOTARIA },
  };
}

export function schemaMigas(migas) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: migas.map((m, i) => ({ '@type': 'ListItem', position: i + 1, name: m.nombre, item: abs(m.ruta) })),
  };
}

export function schemaFAQ(preguntas) {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: preguntas.map((q) => ({ '@type': 'Question', name: q.p, acceptedAnswer: { '@type': 'Answer', text: q.r } })),
  };
}

export function schemaServicio(s) {
  return {
    '@context': 'https://schema.org',
    '@type': 'Service',
    '@id': `${abs(rutaServicio(s.slug))}#servicio`,
    name: s.nombre,
    serviceType: s.nombre,
    description: s.lead,
    url: abs(rutaServicio(s.slug)),
    provider: { '@id': ID_NOTARIA },
    areaServed: N.areas_atendidas.map((c) => ({ '@type': 'City', name: `${c}, Chihuahua` })),
    availableChannel: {
      '@type': 'ServiceChannel',
      serviceUrl: abs('/contacto/'),
      servicePhone: { '@type': 'ContactPoint', telephone: N.telefonos.whatsapp_e164, contactOption: 'WhatsApp' },
      serviceLocation: { '@id': ID_NOTARIA },
    },
  };
}
