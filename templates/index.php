<?php
$titulo = "{{TITULO}}";
$resumen = "{{RESUMEN}}";
$imagen = "{{IMAGEN}}";
$redireccion = "{{REDIRECCION}}";
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta property="og:title" content="<?php echo $titulo; ?>" />
    <meta property="og:description" content="<?php echo $resumen; ?>" />
    <meta property="og:image" content="<?php echo $imagen; ?>" />
    <meta property="og:type" content="article" />
    <title><?php echo $titulo; ?></title>
    <script>window.location.href = "<?php echo $redireccion; ?>";</script>
</head>
<body><p>Cargando contenido...</p></body>
</html>