// 等待 HTML 文件完全載入後再執行
document.addEventListener('DOMContentLoaded', () => {

    // 選取我們要操作的 '.rotating-a' 元素
    const rotatingA = document.querySelector('.rotating-a');

    // 只有在元素存在時才新增監聽器
    if (rotatingA) {
        // 監聽整個 body 上的滑鼠移動事件
        document.body.addEventListener('mousemove', (e) => {
            // 獲取視窗的中心點座標
            const centerX = window.innerWidth / 2;
            const centerY = window.innerHeight / 2;

            // 計算滑鼠相對於中心點的位置
            const mouseX = e.clientX - centerX;
            const mouseY = e.clientY - centerY;

            // 定義旋轉的靈敏度，數值越大轉得越快
            const sensitivity = 0.3;

            // 根據滑鼠位置計算旋轉角度
            // Y 軸旋轉由滑鼠的 X 位置控制
            const rotateY = mouseX * sensitivity;
            // X 軸旋轉由滑鼠的 Y 位置控制 (加上負號讓上下移動更直觀)
            const rotateX = -mouseY * sensitivity;

            // 將計算出的角度應用到元素的 transform 樣式上
            rotatingA.style.transform = `rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
        });

        // (可選) 當滑鼠移出視窗時，讓 "A" 恢復原狀
        document.body.addEventListener('mouseleave', () => {
            rotatingA.style.transform = 'rotateX(0deg) rotateY(0deg)';
        });
    }
});