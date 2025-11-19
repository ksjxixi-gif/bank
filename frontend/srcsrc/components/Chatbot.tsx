import { useState } from 'react';

const Chatbot = () => {
    const [isOpen, setIsOpen] = useState(false);

    return (
        <div>
            <button
                className="fixed bottom-4 right-4 bg-blue-500 text-white p-4 rounded-full shadow-lg"
                onClick={() => setIsOpen(!isOpen)}
            >
                Chat
            </button>
            {isOpen && (
                <div className="fixed bottom-20 right-4 w-96 h-[500px] bg-white rounded-lg shadow-lg flex flex-col">
                    <div className="bg-gray-200 p-4 rounded-t-lg">
                        <h2 className="text-lg font-bold">Chatbot</h2>
                    </div>
                    <div className="flex-grow p-4">
                        {/* Chat messages will go here */}
                    </div>
                    <div className="p-4 border-t">
                        <input
                            type="text"
                            placeholder="Type a message..."
                            className="w-full p-2 border rounded"
                        />
                    </div>
                </div>
            )}
        </div>
    );
};

export default Chatbot;
