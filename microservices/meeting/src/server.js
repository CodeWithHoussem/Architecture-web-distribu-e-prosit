const { Eureka } = require('eureka-js-client');
const app = require('./app');

// Le port vient de la variable d'environnement PORT (plusieurs instances possibles)
const PORT = parseInt(process.env.PORT, 10) || 8083;
const HOST = process.env.HOST_NAME || 'localhost';
const EUREKA_HOST = process.env.EUREKA_HOST || 'localhost';
const EUREKA_PORT = parseInt(process.env.EUREKA_PORT, 10) || 8761;

const eurekaClient = new Eureka({
  instance: {
    app: 'MEETING',                       // nom dans Eureka
    instanceId: `${HOST}:meeting:${PORT}`, // unique par instance
    hostName: HOST,
    ipAddr: '127.0.0.1',
    port: { $: PORT, '@enabled': true },
    vipAddress: 'meeting',
    // Liens publiés dans Eureka : le lien de l'instance dans le dashboard ouvre /info
    healthCheckUrl: `http://${HOST}:${PORT}/health`,
    statusPageUrl: `http://${HOST}:${PORT}/info`,
    dataCenterInfo: {
      '@class': 'com.netflix.appinfo.InstanceInfo$DefaultDataCenterInfo',
      name: 'MyOwn',
    },
  },
  eureka: {
    host: EUREKA_HOST,
    port: EUREKA_PORT,
    servicePath: '/eureka/apps/',
    maxRetries: 10,
    requestRetryDelay: 2000,
  },
});

const server = app.listen(PORT, () => {
  console.log(`meeting microservice running on http://localhost:${PORT}`);
  console.log(`Swagger UI: http://localhost:${PORT}/swagger-ui`);

  // Enregistrement dans Eureka au démarrage
  eurekaClient.start((error) => {
    console.log(error ? `Eureka registration failed: ${error}` : 'MEETING registered in Eureka');
  });
});

// Désenregistrement propre à l'arrêt
const shutdown = () => {
  eurekaClient.stop(() => server.close(() => process.exit(0)));
};
process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
