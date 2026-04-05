import React, { useRef, useMemo } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { Float, MeshDistortMaterial, PerspectiveCamera, Stars, Float as FloatDrei, PresentationControls } from '@react-three/drei';
import * as THREE from 'three';

const LeafModel = ({ isScanning }) => {
  const meshRef = useRef();
  
  // Custom Leaf Shape
  const leafShape = useMemo(() => {
    const shape = new THREE.Shape();
    // Simplified leaf geometry: two curved paths
    shape.moveTo(0, -2);
    shape.quadraticCurveTo(2, 0, 0, 2);
    shape.quadraticCurveTo(-2, 0, 0, -2);
    return shape;
  }, []);

  const extrudeSettings = {
    steps: 1,
    depth: 0.2,
    bevelEnabled: true,
    bevelThickness: 0.1,
    bevelSize: 0.2,
    bevelOffset: 0,
    bevelSegments: 5
  };

  useFrame((state) => {
    const time = state.clock.getElapsedTime();
    if (meshRef.current) {
      // Smooth continuous rotation
      meshRef.current.rotation.y += isScanning ? 0.05 : 0.01;
      // Gentle floating animation
      meshRef.current.position.y = Math.sin(time) * 0.2;
    }
  });

  return (
    <group ref={meshRef}>
      {/* Main Leaf Mesh */}
      <mesh>
        <extrudeGeometry args={[leafShape, extrudeSettings]} />
        <MeshDistortMaterial
          opacity={0.6}
          transparent
          distort={0.4} 
          speed={2}
          color={isScanning ? "#06b6d4" : "#10b981"}
          wireframe
        />
      </mesh>
      
      {/* Inner Glowing Core */}
      <mesh scale={[0.9, 0.9, 0.9]}>
        <extrudeGeometry args={[leafShape, extrudeSettings]} />
        <meshBasicMaterial 
          color={isScanning ? "#22d3ee" : "#34d399"} 
          transparent 
          opacity={0.15}
        />
      </mesh>

      {/* Disease Spots (Holographic Points) */}
      <group position={[0.5, 0.5, 0.2]}>
        <mesh>
          <sphereGeometry args={[0.1, 16, 16]} />
          <meshBasicMaterial color="#f43f5e" />
        </mesh>
      </group>
      <group position={[-0.8, -0.4, 0.15]}>
        <mesh>
          <sphereGeometry args={[0.15, 16, 16]} />
          <meshBasicMaterial color="#f97316" />
        </mesh>
      </group>
    </group>
  );
};

const ScannerRings = ({ isScanning }) => {
  const ringRef = useRef();
  
  useFrame((state) => {
    const time = state.clock.getElapsedTime();
    if (ringRef.current) {
      ringRef.current.rotation.z += 0.02;
      ringRef.current.rotation.x = Math.PI / 2 + Math.sin(time * 0.5) * 0.2;
    }
  });

  return (
    <group ref={ringRef}>
      {/* Outer Rotating Ring */}
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <ringGeometry args={[2.5, 2.55, 64]} />
        <meshBasicMaterial color="#06b6d4" transparent opacity={0.3} side={THREE.DoubleSide} />
      </mesh>
      
      {/* Vertical Scan Line Effect */}
      {isScanning && (
        <mesh position={[0, Math.sin(Date.now() * 0.005) * 2, 0]}>
           <boxGeometry args={[4, 0.05, 4]} />
           <meshBasicMaterial color="#06b6d4" transparent opacity={0.4} />
        </mesh>
      )}
    </group>
  );
};

const HolographicLeaf = ({ isScanning }) => {
  return (
    <div className="w-full h-full cursor-grab active:cursor-grabbing">
      <Canvas shadows>
        <PerspectiveCamera makeDefault position={[0, 0, 6]} fov={50} />
        <ambientLight intensity={0.5} />
        <pointLight position={[10, 10, 10]} intensity={1} color="#06b6d4" />
        <pointLight position={[-10, -10, -10]} intensity={0.5} color="#10b981" />
        
        <PresentationControls
          global
          config={{ mass: 2, tension: 500 }}
          snap={{ mass: 4, tension: 1500 }}
          rotation={[0, 0.3, 0]}
          polar={[-Math.PI / 3, Math.PI / 3]}
          azimuth={[-Math.PI / 1.4, Math.PI / 1.4]}
        >
          <Float speed={2} rotationIntensity={0.5} floatIntensity={1}>
            <LeafModel isScanning={isScanning} />
          </Float>
        </PresentationControls>

        <ScannerRings isScanning={isScanning} />
        
        {/* Tech Environment */}
        <Stars radius={100} depth={50} count={5000} factor={4} saturation={0} fade speed={1} />
        <gridHelper 
          args={[30, 30, "#06b6d4", "#06b6d4"]} 
          position={[0, -4, 0]} 
          rotation={[0, 0, 0]} 
          transparent 
          opacity={0.05} 
        />
        
      </Canvas>
    </div>
  );
};

export default HolographicLeaf;
